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
