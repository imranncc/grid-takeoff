from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import demo
import takeoff as t


class Workflow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.base = Path(temp.name) / "samples"
        demo.fixtures(cls.base)
        cls.doc = t.pdf.open(cls.base / "native.pdf")
        cls.scan = t.pdf.open(cls.base / "scan.pdf")
        cls.addClassCleanup(cls.doc.close)
        cls.addClassCleanup(cls.scan.close)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name)

    def test_vector(self):
        self.assertEqual(t.rectangles(self.doc[0]), [(30, 85, 270, 300), (310, 85, 550, 300)])
        self.assertFalse(t.rectangles(self.scan[0]))

    def test_small_rectangles(self):
        with t.pdf.open() as doc:
            page = doc.new_page()
            page.draw_rect((10,10,30,30))
            self.assertEqual(t.rectangles(page), [])

    def test_identical_borders(self):
        with t.pdf.open() as doc:
            page = doc.new_page()
            for _ in range(2):
                page.draw_rect((10,10,110,110))
            self.assertEqual(len(t.rectangles(page)), 1)

    def test_selectable(self):
        self.assertEqual(t.native(self.doc[0], (30, 85, 270, 300)).splitlines(),
                         ["P27", "CLAMP", "CLAMP", "SLEEVE"])
        self.assertFalse(t.native(self.scan[0], self.scan[0].rect))

    def test_rotation(self):
        with t.pdf.open(self.base / "native.pdf") as doc:
            page = doc[0]
            page.set_rotation(90)
            self.assertIn("P27", t.native(page, t.rectangles(page)[0]))
