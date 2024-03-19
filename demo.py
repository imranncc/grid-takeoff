"""Generate two invented drawings in both searchable and scanned form."""
from pathlib import Path
import sys

import pymupdf as pdf


def fixtures(output):
    output.mkdir()
    with pdf.open() as source, pdf.open() as scans:
        for i in (1, 2):
            page = source.new_page(width=600, height=400)
            page.insert_text((35, 45), f"DWG: GRID-{i}", fontsize=22)
            for x, pole, parts in [(30, "P27", ["CLAMP", "CLAMP", "SLEEVE"]),
                                   (310, "P38", ["CLAMP", "FUSE"])]:
                page.draw_rect((x, 85, x + 240, 300), width=2)
                for line, text in enumerate([pole, *parts]):
                    page.insert_text((x + 22, 130 + 40 * line), text, fontsize=22)
            image = page.get_pixmap(dpi=180).tobytes("png")
            scan = scans.new_page(width=600, height=400)
            scan.insert_image(scan.rect, stream=image)
        source.save(output / "native.pdf")
        scans.save(output / "scan.pdf")


if __name__ == "__main__":
    fixtures(Path(sys.argv[1]))
