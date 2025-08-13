import unittest
from pathlib import Path
import re


class Examples(unittest.TestCase):
    def test_nested_edges(self):
        outer, inner = (1, 1, 9, 9), (2, 2, 8, 8)
        label = (5, 5)
        hits = [box for box in (outer, inner)
                if box[0] < label[0] < box[2] and box[1] < label[1] < box[3]]
        self.assertEqual(len(hits), 2)
        self.assertEqual(len({label for _ in hits}), 1)
        self.assertFalse(inner[0] < 1.5 < inner[2])
    def test_receipt_reimport(self):
        first = ["A clamp"]
        growing = first + ["B sleeve"]
        self.assertEqual((first + growing).count("A clamp"), 2)
        self.assertEqual((first + growing[len(first):]).count("A clamp"), 1)
        self.assertNotEqual("A clamp".split(), ["A clamp"])
    def test_contrast_and_clipping(self):
        samples = [0, 90, 150, 255]
        stretch = [max(0, min(255, 120 + 2 * (s - 120))) for s in samples]
        self.assertEqual(stretch, [0, 60, 180, 255])
        self.assertGreater(stretch[2] - stretch[1], samples[2] - samples[1])
        self.assertLess(stretch[0], abs(120 + 2 * (samples[0] - 120)))
    def test_drag_direction(self):
        def area(start, end):
            return max(0, end[0] - start[0]) * max(0, end[1] - start[1])
        a, b = (3, 2), (15, 12)
        self.assertEqual(area(a, b), 120)
        self.assertEqual(area(b, a), 0)
        corners = [sorted(axis) for axis in zip(b, a)]
        self.assertEqual(area(*zip(*corners)), 120)
    def test_pixels_and_reply_budget(self):
        rows = [(dpi, tokens, round(72 / 72 * dpi) ** 2)
                for dpi, tokens in [(72, 300), (300, 300), (300, 8000)]]
        self.assertEqual(rows[0][2], 5184)
        self.assertEqual(rows[1][2], 90000)
        self.assertEqual(rows[2][2], rows[1][2])
        self.assertNotEqual(rows[2][1], rows[1][1])
    def test_occupancy_and_count(self):
        from collections import Counter
        cells = {"E3": "A", "E8": 2}
        next_cell = {r: next(c for c in "EF" if c + r not in cells) for r in "35"}
        self.assertEqual(next_cell, {"3": "F", "5": "E"})
        lines = ["clamp", "clamp", "sleeve"]
        self.assertEqual(cells["E8"] + Counter(lines)["clamp"], 4)
        self.assertNotEqual(cells["E8"] + int("clamp" in lines), 4)
    def test_manual_prompt_hypothesis(self):
        values = ["0000-0000000", "0000–0000000", ""]
        self.assertEqual([bool(re.fullmatch(r"[0-9]{4}-[0-9]{7}", v)) for v in values],
                         [True, False, False])
        self.assertEqual(list(map(bool, values)), [True, True, False])
    def test_summary_and_persistence(self):
        import json
        response = {"summary": {"clamp": 2}, "cells": {}}
        reopened = json.loads(json.dumps(response))
        self.assertEqual(reopened["summary"]["clamp"], 2)
        self.assertNotIn("E8", reopened["cells"])
        response["cells"]["E8"] = 2
        self.assertEqual(json.loads(json.dumps(response))["cells"]["E8"], 2)

class Guide(unittest.TestCase):
    def test_case_links(self):
        docs = Path(__file__).parent / "docs"
        records = (docs / "decisions.md").read_text(encoding="utf8")
        ids = re.findall(r"^## (D\d+) ", records, re.M)
        self.assertEqual(len(ids), len(set(ids)))
        cases, seen = [], set()
        for file in sorted(docs.glob("[1-8]-*.md")):
            for block in file.read_text(encoding="utf8").split("\n## ")[1:]:
                cases.append(int(block.split()[0]))
                refs = re.findall(r"\[(D\d+)\]\(decisions.md#(d\d+)\)", block)
                self.assertTrue(refs)
                for key, anchor in refs:
                    self.assertIn(key, ids)
                    self.assertEqual(anchor, key.lower())
                    self.assertIn('<a id="' + anchor + '"></a>', records)
                    seen.add(key)
                self.assertRegex(block, r"(?s)Risk\. .+\n\nObservation\. .+")
        self.assertEqual(seen, set(ids))
        self.assertEqual(cases, list(range(1, len(cases) + 1)))


if __name__ == "__main__":
    unittest.main()
