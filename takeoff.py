"""Local drawing takeoff. Coordinates use displayed PDF points."""
from pathlib import Path
import re

import pymupdf as pdf


def rectangles(page):
    boxes = set()
    for path in page.get_drawings():
        for command in path["items"]:
            if command[0] == "re":
                bounds = command[1] * page.rotation_matrix & page.rect
                if bounds.width >= 45 and bounds.height >= 25:
                    boxes.add(tuple(bounds))
    return sorted(boxes, key=lambda box: (box[1], box[0]))


def native(page, box):
    clip = pdf.Rect(box) * page.derotation_matrix
    return page.get_text("text", clip=clip, sort=True).strip()


def drawing(text):
    labels = re.findall(
        r"(?im)^\s*(?:DWG|DRAWING)(?:[ \t]+(?:NO\.?|NUMBER))?[ \t:#]+"
        r"([A-Z0-9][A-Z0-9._-]{0,63})[ \t]*$", text)
    unique = {s for s in labels if any(c.isdigit() for c in s)}
    return unique.pop() if len(unique) == 1 else ""
from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    sheet: str
    page: int
    header: str
    number: int
    parts: tuple[str, ...]


def parse(sheet, page, text):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", sheet):
        raise ValueError("Supply a drawing ID using letters, digits, dot, dash or underscore")
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    header = re.fullmatch(r"P(?:OLE)?[ #:-]*(\d{1,12})", lines[0], re.I) if lines else None
    if not header or len(lines) < 2:
        raise ValueError("Expected a pole heading like P07 and at least one part")
    if any(len(line) > 500 or re.fullmatch(r"P(?:OLE)?[ #:-]*\d+", line, re.I)
           or re.search(r"[\x00-\x1f]", line) for line in lines[1:]):
        raise ValueError("Select one pole at a time and check the component lines")
    return Item(sheet, page, lines[0], int(header[1]), tuple(lines[1:]))


def receipts(items, folder):
    groups = {}
    for item in items:
        groups.setdefault(item.sheet, []).append("\n".join((item.header, *item.parts)))
    for index, (sheet, blocks) in enumerate(groups.items(), 1):
        with (folder / f"{index:03}-{sheet}.txt").open("x", encoding="utf8") as out:
            out.write("\n\n".join(blocks) + "\n")
import math
import subprocess

import cv2
import numpy as np


def raster(page, box, dpi=144):
    area = pdf.Rect(box) & page.rect
    if area.is_empty or not 72 <= dpi <= 400:
        raise ValueError("Invalid crop or resolution")
    if math.ceil(area.width * dpi / 72) * math.ceil(area.height * dpi / 72) > 32_000_000:
        raise ValueError("Crop too large. Select a smaller region or lower the resolution")
    pix = page.get_pixmap(clip=area, dpi=dpi, colorspace=pdf.csGRAY, alpha=False)
    return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)


def contours(image, scale):
    mask = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)[1]
    edges = cv2.findContours(mask, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)[0]
    boxes = []
    for contour in sorted(edges, key=cv2.contourArea, reverse=True):
        x, y, w, h = cv2.boundingRect(contour)
        if w < 45 * scale or h < 25 * scale or cv2.contourArea(contour) < .86 * w * h:
            continue
        rect = tuple(v / scale for v in (x, y, x + w, y + h))
        if all(max(abs(a - b) for a, b in zip(rect, old)) > 5 for old in boxes):
            boxes.append(rect)
    return sorted(boxes, key=lambda b: (b[1], b[0]))


def ocr(image, layout=6):
    ok, data = cv2.imencode(".png", image)
    if not ok:
        raise ValueError("Cannot encode crop")
    try:
        reply = subprocess.run(
            ["tesseract", "stdin", "stdout", "-l", "eng", "--psm", str(layout)],
            input=data.tobytes(), capture_output=True, timeout=45, check=True)
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError("Local OCR failed. Check Tesseract and English data") from exc
    return reply.stdout.decode("utf8").strip()


def region(page, points):
    x, y, u, v = points
    if not all(math.isfinite(n) for n in points):
        raise ValueError("Invalid coordinates")
    area = pdf.Rect(min(x, u), min(y, v), max(x, u), max(y, v)) & page.rect
    if area.width < 2 or area.height < 2:
        raise ValueError("Drag a larger box inside the sheet")
    return tuple(area)


def read_box(page, points, mode="auto"):
    area = region(page, points)
    if mode != "ocr":
        text = native(page, area)
        if text or mode == "native":
            return text
    return ocr(raster(page, area, 288))


def candidates(page, mode):
    boxes = rectangles(page) if mode != "ocr" else []
    if not boxes and mode != "native":
        dpi = max(72, min(144, int(72 * math.sqrt(28_000_000 / page.rect.get_area()))))
        boxes = contours(raster(page, page.rect, dpi), dpi / 72)
    for box in boxes:
        inset = tuple(pdf.Rect(box) + (3, 3, -3, -3))
        yield inset, read_box(page, inset, mode)


def identify(page, mode):
    text = page.get_text()
    if mode == "ocr" or (mode == "auto" and not text.strip()):
        text = ocr(raster(page, page.rect, 144), 11)
    return drawing(text)


def extract(doc, mode="auto", ids=None, selections=None):
    ids = ids or {}
    selections = selections or {}
    if not len(doc) or any(p < 1 or p > len(doc) for p in [*ids, *selections]):
        raise ValueError("Check the one-based page numbers")
    output = []
    for number, page in enumerate(doc, 1):
        if selections and number not in selections:
            continue
        sheet = ids.get(number) or identify(page, mode)
        if not sheet:
            raise ValueError(f"Page {number} needs --id {number}=SHEET or manual review")
        start = len(output)
        if selections:
            texts = (read_box(page, box, mode) for box in selections[number])
        else:
            texts = (value for _, value in candidates(page, mode))
        for text in texts:
            try:
                output.append(parse(sheet, number, text))
            except ValueError as exc:
                raise ValueError(f"Review page {number} or select boxes manually. {exc}") from exc
        if len(output) == start:
            raise ValueError(f"No boxes on page {number}. Use manual selection")
    return output
from collections import Counter

from openpyxl import Workbook, load_workbook


def literal(cell, value):
    cell.value = value
    if isinstance(value, str):
        cell.data_type = "s"


def register(items, path, master=None):
    if not items or path.exists():
        raise ValueError("Use a new destination and at least one selection")
    book = load_workbook(master) if master else Workbook()
    sheet = book.worksheets[0]
    if not master:
        sheet.title = "Takeoff"
        sheet["B3"], sheet["B5"], sheet["B6"] = "Drawing", "Pole", "Number"
        sheet.column_dimensions["B"].width = 32
        sheet.freeze_panes = "E8"
        for row, part in enumerate(sorted({p for item in items for p in item.parts}), 8):
            literal(sheet.cell(row, 2), part)
    lookup = {}
    for row in range(8, sheet.max_row + 1):
        raw = sheet.cell(row, 2).value
        if raw is None or not str(raw).strip():
            continue
        key = str(raw).strip()
        if key in lookup:
            raise ValueError(f"Duplicate master entry at row {row}")
        lookup[key] = row
    if max(lookup.values(), default=7) >= 297:
        raise ValueError("Master overlaps the review area beginning at row 297")
    column = 5
    for item in items:
        while column <= 16384 and sheet.cell(5, column).value is not None:
            column += 1
        if column > 16384:
            raise ValueError("No free Excel column")
        for row, value in [(3, item.sheet), (5, item.header), (6, item.number)]:
            cell = sheet.cell(row, column)
            if cell.value is not None and (row != 3 or cell.value != value):
                raise ValueError("Conflicting values under a free header")
            literal(cell, value)
        review = 297
        for part, count in Counter(item.parts).items():
            if part in lookup:
                cell = sheet.cell(lookup[part], column)
                current = cell.value if cell.value is not None else 0
                if not re.fullmatch("[0-9]+", str(current)):
                    raise ValueError(f"Invalid count at {cell.coordinate}")
                cell.value = int(current) + count
            else:
                for _ in range(count):
                    while sheet.cell(review, column).value is not None:
                        review += 1
                    literal(sheet.cell(review, column), part)
                    review += 1
        column += 1
    book.save(path)
    book.close()
import json
import tempfile


def export(items, destination, master=None):
    destination = Path(destination).absolute()
    if destination.exists() or destination.is_symlink():
        raise ValueError("Choose a new output folder")
    with tempfile.TemporaryDirectory(dir=destination.parent) as work:
        batch = Path(work) / "result"
        batch.mkdir()
        path = batch / "takeoff.xlsx"
        register(items, path, master)
        receipts(items, batch)
        check = load_workbook(path)
        sheet = check.worksheets[0]
        saved = Counter((sheet.cell(3, c).value, sheet.cell(5, c).value,
                         sheet.cell(6, c).value) for c in range(5, sheet.max_column + 1))
        check.close()
        if Counter((i.sheet, i.header, i.number) for i in items) - saved:
            raise ValueError("Saved headers did not match the selections")
        (batch / "selections.json").write_text(
            json.dumps([vars(item) for item in items], ensure_ascii=False, indent=2) + "\n",
            encoding="utf8")
        if destination.exists():
            raise ValueError("Destination changed during export")
        batch.rename(destination)
    return destination / "takeoff.xlsx"
import argparse


def options(values, boxes=False):
    output = {}
    for value in values:
        page, arg = value.split("=", 1)
        number = int(page)
        if boxes:
            coords = list(map(float, arg.split(",")))
            if len(coords) != 4:
                raise ValueError("Provide four point coordinates")
            output.setdefault(number, []).append(coords)
        else:
            if number in output or not arg:
                raise ValueError("Specify each drawing ID once")
            output[number] = arg
    return output


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--master", type=Path)
    parser.add_argument("--mode", choices=["auto", "native", "ocr"], default="auto")
    parser.add_argument("--box", action="append", default=[], metavar="PAGE=X,Y,X,Y")
    parser.add_argument("--id", action="append", default=[], metavar="PAGE=NAME")
    parser.add_argument("--review", action="store_true")
    args = parser.parse_args(argv)
    try:
        with pdf.open(args.pdf) as doc:
            if not doc.is_pdf or doc.needs_pass or not len(doc):
                raise ValueError("Choose a readable, unlocked PDF")
            if args.review:
                if args.box:
                    raise ValueError("Use interactive selection or --box separately")
                import review
                return review.run(doc, args)
            items = extract(doc, args.mode, options(args.id), options(args.box, True))
            print(export(items, args.output, args.master))
    except Exception as exc:
        parser.exit(1, f"Takeoff stopped. {exc}\n")


if __name__ == "__main__":
    main()
