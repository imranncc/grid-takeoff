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

    def test_identity(self):
        self.assertEqual(t.drawing("DRAWING NO. 1234-1234567"), "1234-1234567")
        self.assertEqual(t.drawing("DWG: A2\nDWG: A2"), "A2")
        self.assertFalse(t.drawing("DWG: A2\nDWG: A3"))
        self.assertFalse(t.drawing("DRAWING NO"))

    def test_unlabelled_numbers(self):
        self.assertFalse(t.drawing("1234-1234567\nP22"))

    def item(self, text="P007\nCLAMP\nCLAMP\nFUSE", sheet="A1"):
        return t.parse(sheet, 1, text)

    def test_header(self):
        item = self.item()
        self.assertEqual((item.header, item.number), ("P007", 7))
        self.assertEqual(item.parts.count("CLAMP"), 2)
        self.assertEqual(self.item("Pole #9\nheavy clamp").parts, ("heavy clamp",))

    def test_unit_separation(self):
        self.assertEqual(self.item("P1\n A  B \n\nC").parts, ("A  B","C"))

    def test_reject_unsafe_id(self):
        for label in ("../folder", "", "A/B", "A\nB", "=2"):
            with self.assertRaises(ValueError):
                self.item(sheet=label)

    def test_receipts(self):
        t.receipts([self.item(), self.item(sheet="B2"), self.item()], self.path)
        self.assertEqual((self.path / "001-A1.txt").read_text().count("P007"), 2)
        self.assertEqual((self.path / "002-B2.txt").read_text().count("P007"), 1)

    def test_prevent_receipt_replacement(self):
        t.receipts([self.item()], self.path)
        with self.assertRaises(FileExistsError):
            t.receipts([self.item()], self.path)

    def test_unicode(self):
        t.receipts([self.item("P1\n10 Ω fuse")], self.path)
        self.assertEqual((self.path / "001-A1.txt").read_text(), "P1\n10 Ω fuse\n")

    def test_scale(self):
        self.assertEqual(t.raster(self.doc[0], (0, 0, 12, 10), 288).shape, (40, 48))
        with self.assertRaises(ValueError):
            t.raster(self.doc[0], (0, 0, 12, 10), 1200)

    def test_pixel_limit(self):
        with t.pdf.open() as doc:
            page = doc.new_page(width=9000, height=9000)
            with self.assertRaisesRegex(ValueError,"large"):
                t.raster(page,page.rect)

    def test_raster_edges(self):
        page = self.scan[0]
        boxes = t.contours(t.raster(page, page.rect), 2)
        self.assertEqual(len(boxes), 2)
        self.assertAlmostEqual(boxes[1][0], 310, delta=2)

    def test_blank(self):
        self.assertFalse(t.contours(t.np.full((200, 200), 255, dtype="uint8"), 1))

    def test_scale_independent_edges(self):
        page = self.scan[0]
        a,b = [t.contours(t.raster(page,page.rect,dpi),dpi/72) for dpi in [72,144]]
        self.assertEqual(len(a),len(b))
        self.assertLessEqual(max(abs(x-y) for x,y in zip(a[0],b[0])),1)

    def test_actual_ocr(self):
        text = t.ocr(t.raster(self.scan[0], (36, 92, 264, 290), 288))
        self.assertEqual(text.splitlines(), ["P27", "CLAMP", "CLAMP", "SLEEVE"])

    def test_missing_binary(self):
        with patch.object(t.subprocess, "run", side_effect=FileNotFoundError):
            with self.assertRaisesRegex(ValueError, "Tesseract"):
                t.ocr(t.raster(self.doc[0], (0, 0, 30, 30)))

    def test_reverse(self):
        self.assertEqual(t.region(self.doc[0], (100, 50, -40, -20)), (0, 0, 100, 50))

    def test_native_shortcut(self):
        with patch.object(t, "ocr", side_effect=AssertionError):
            self.assertIn("P27", t.read_box(self.doc[0], (270, 300, 30, 85)))
            self.assertFalse(t.read_box(self.scan[0], (30, 85, 270, 300), "native"))

    def test_right_edge(self):
        self.assertEqual(t.region(self.doc[0],(588,390,630,420)),(588,390,600,400))

    def test_current_page(self):
        self.assertEqual(t.read_box(self.doc[1],(0,0,250,70)), "DWG: GRID-2")

    def test_reading_direction(self):
        self.assertEqual(t.read_box(self.doc[1],(310,85,550,300)),
                         t.read_box(self.doc[1],(550,300,310,85)))

    def test_invalid_drag(self):
        for rect in [(3, 4, 3, 20), (800, 900, 840, 940), (0, 1, float("nan"), 3)]:
            with self.assertRaises(ValueError):
                t.region(self.doc[0], rect)

    def test_proposals(self):
        found = list(t.candidates(self.doc[1], "native"))
        self.assertEqual([v.splitlines()[0] for _, v in found], ["P27", "P38"])

    def test_scan_matches_searchable(self):
        items = t.extract(self.doc)
        self.assertEqual(t.extract(self.scan), items)
        self.assertEqual([(x.page, x.sheet, x.number) for x in items],
                         [(1, "GRID-1", 27), (1, "GRID-1", 38),
                          (2, "GRID-2", 27), (2, "GRID-2", 38)])

    def test_no_boxes(self):
        with t.pdf.open() as doc:
            doc.new_page()
            with self.assertRaisesRegex(ValueError,"No boxes"):
                t.extract(doc,"native",{1:"A"})

    def test_repeated_selection(self):
        rect = (30, 85, 270, 300)
        items = t.extract(self.doc, selections={2: [rect, rect]})
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0], items[1])
        self.assertEqual(items[0].page, 2)

    def test_no_partial_results(self):
        with self.assertRaises(ValueError):
            t.extract(self.doc, "native", selections={1: [(30,85,270,300), (0,0,20,20)]})

    def test_manual_identity_precedence(self):
        self.assertEqual(t.extract(self.doc,ids={1:"B7"})[0].sheet,"B7")

    def test_avoid_native_ocr(self):
        with patch.object(t,"ocr",side_effect=AssertionError):
            self.assertEqual(len(t.extract(self.doc)),4)

    def test_page_range(self):
        with self.assertRaises(ValueError):
            t.extract(self.doc, ids={3: "A"})

    def saved(self, cells, items=None):
        master = self.path / "master.xlsx"
        book = t.Workbook()
        for name, value in cells.items():
            book.active[name] = value
        book.save(master)
        old = master.read_bytes()
        out = self.path / "out.xlsx"
        t.register(items or [self.item()], out, master)
        self.assertEqual(master.read_bytes(), old)
        saved = t.load_workbook(out)
        self.addCleanup(saved.close)
        return saved.active

    def test_count(self):
        ws = self.saved({"B8": "CLAMP"})
        self.assertEqual([ws[c].value for c in ("E3","E5","E6","E8","E297")],
                         ["A1", "P007", 7, 2, "FUSE"])

    def test_occupied_review(self):
        ws = self.saved({"B8": "CLAMP", "E297": "kept"})
        self.assertEqual(ws["E298"].value, "FUSE")

    def test_increment(self):
        self.assertEqual(self.saved({"B8": "CLAMP", "E8": "3"})["E8"].value, 5)

    def test_gap_in_list(self):
        self.assertEqual(self.saved({"B8":"FUSE","B10":"CLAMP"})["E10"].value,2)

    def test_beyond_z(self):
        ws = self.saved({**{chr(i)+"5": "busy" for i in range(69,91)}, "B8":"CLAMP"})
        self.assertEqual(ws["AA8"].value, 2)

    def test_full_register(self):
        from openpyxl.utils import get_column_letter
        with self.assertRaisesRegex(ValueError,"free Excel"):
            self.saved({get_column_letter(i)+"5":"busy" for i in range(5,16385)})

    def test_conflicting_identity(self):
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            self.saved({"E3":"different"})

    def test_ambiguous_keys(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.saved({"B9":" CLAMP", "B10":"CLAMP"})

    def test_trim_master(self):
        self.assertEqual(self.saved({"B8":" CLAMP "})["E8"].value,2)

    def test_first_sheet(self):
        master = self.path/"two.xlsx"
        book = t.Workbook()
        book.active["B8"]="CLAMP"
        book.active=book.create_sheet("Other")
        book.save(master)
        out=self.path/"saved.xlsx"
        t.register([self.item()],out,master)
        self.assertEqual(t.load_workbook(out).worksheets[0]["E8"].value,2)

    def test_blank_slot(self):
        ws = self.saved({"E5": 0, "G5": "busy"})
        self.assertEqual(ws["F5"].value, "P007")

    def test_two_drawings(self):
        ws = self.saved({"B8": "CLAMP"}, t.extract(self.doc))
        self.assertEqual([ws[c+"8"].value for c in "EFGH"], [2,1,2,1])
        self.assertEqual([ws[c+"3"].value for c in "EG"], ["GRID-1","GRID-2"])

    def test_leading_zeros(self):
        ws = self.saved({}, [self.item("P0001\nCLAMP")])
        self.assertEqual((ws["E5"].value,ws["E6"].value),("P0001",1))

    def test_header_rejection(self):
        for text in ["P8", "Here is the answer\nP1\nCLAMP", "P2\nP3\nCLAMP", ""]:
            with self.assertRaises(ValueError):
                self.item(text)

    def test_formula_text(self):
        ws = self.saved({}, [self.item("P1\n=1+2")])
        self.assertEqual(ws["E297"].data_type, "s")
        self.assertEqual(ws["E297"].value, "=1+2")

    def test_exact_lookup(self):
        ws = self.saved({"B8":"O1", "B9":"01"}, [self.item("P1\n01\n**O1**")])
        self.assertIsNone(ws["E8"].value)
        self.assertEqual(ws["E9"].value, 1)
        self.assertEqual(ws["E297"].value, "**O1**")

    def test_review_duplicates(self):
        ws = self.saved({})
        self.assertEqual([ws[f"E{r}"].value for r in range(297,300)],["CLAMP","CLAMP","FUSE"])

    def test_bad_count(self):
        with self.assertRaisesRegex(ValueError, "Invalid count"):
            self.saved({"B8":"CLAMP", "E8":"many"})

    def test_overlapping_master(self):
        with self.assertRaisesRegex(ValueError, "overlaps"):
            self.saved({"B297":"CLAMP"})

    def test_save_exception(self):
        with patch.object(t.Workbook,"save",side_effect=PermissionError):
            with self.assertRaises(PermissionError):
                t.register([self.item()],self.path/"bad.xlsx")
        self.assertFalse((self.path/"bad.xlsx").exists())

    def test_missing_master(self):
        with self.assertRaises(FileNotFoundError):
            t.export([self.item()], self.path/"out", self.path/"missing.xlsx")
        self.assertFalse((self.path/"out").exists())

    def test_without_template(self):
        saved = t.export(t.extract(self.doc), self.path/"result")
        ws = t.load_workbook(saved).active
        self.assertEqual((ws["B8"].value,ws["E8"].value), ("CLAMP", 2))

    def test_master_copy(self):
        master = self.path/"master.xlsx"
        book = t.Workbook()
        book.active["B9"]="FUSE"
        book.save(master)
        before=master.read_bytes()
        result=t.export([self.item()],self.path/"copy",master)
        self.assertEqual(t.load_workbook(result).active["E9"].value,1)
        self.assertEqual(before,master.read_bytes())

    def test_prevent_overwrite(self):
        with self.assertRaises(ValueError):
            t.export([self.item()], self.path)

    def test_manual_cli(self):
        out = self.path/"manual"
        t.main([str(self.base/"native.pdf"),str(out),"--box","2=270,300,30,85","--id","2=R1"])
        self.assertEqual((out/"001-R1.txt").read_text().splitlines(), ["P27","CLAMP","CLAMP","SLEEVE"])

    def test_cli_options(self):
        with self.assertRaises(ValueError):
            t.options(["1=A1","1=A2"])
        with self.assertRaises(ValueError):
            t.options(["1=1,2,3"],True)

    def test_cli_scan_workbook(self):
        out = self.path/"scan"
        t.main([str(self.base/"scan.pdf"),str(out)])
        ws = t.load_workbook(out/"takeoff.xlsx").active
        self.assertEqual([ws[c].value for c in ("E3","E5","E6","E8","H3","H6","H9")],
                         ["GRID-1","P27",27,2,"GRID-2",38,1])

    def test_cli_manifest(self):
        out = self.path/"bundle"
        t.main([str(self.base/"native.pdf"),str(out)])
        records = t.json.loads((out/"selections.json").read_text())
        self.assertEqual([r["page"] for r in records],[1,1,2,2])
        self.assertEqual(len(list(out.glob("*.txt"))),2)

    def test_recovery(self):
        with patch.object(t,"receipts",side_effect=OSError):
            with self.assertRaises(OSError):
                t.export([self.item()], self.path/"retry")
        self.assertEqual(list(self.path.iterdir()), [])
        self.assertTrue(t.export([self.item()], self.path/"retry").exists())

    def test_no_export_when_id_unresolved(self):
        with patch.object(t,"identify",return_value=""):
            with self.assertRaisesRegex(ValueError,"needs"):
                t.extract(self.doc)

    def review(self, op, **data):
        import review
        args = t.argparse.Namespace(mode="native", id=[], output=self.path/"web", master=None)
        return review.action(self.doc,args,dict(op=op,**data))

    def test_web_persistence(self):
        rows = [{"id":"A1","page":1,"text":"P17\nCLAMP\nCLAMP"}]
        self.assertEqual(self.review("save", rows=rows)["file"], "takeoff.xlsx")
        ws = t.load_workbook(self.path/"web/takeoff.xlsx").active
        self.assertEqual(ws["E8"].value, 2)

    def test_browser_metadata(self):
        self.assertEqual(self.review("info",page=1), dict(count=2,width=600,height=400))

    def test_web_formula(self):
        self.review("save",rows=[dict(page=1,id="A1",text="P4\n=1+2")])
        ws=t.load_workbook(self.path/"web/takeoff.xlsx").active
        self.assertEqual(ws["B8"].data_type,"s")

    def test_review_shape(self):
        self.assertEqual(self.review("identify",page=2), {"id":"GRID-2"})
        self.assertEqual(len(self.review("find",page=1)["rows"]),2)
        with self.assertRaises(ValueError):
            self.review("save", rows=[dict(id="A1",page=0,text="P2\nCLAMP")])

    def test_web_empty_submission(self):
        with self.assertRaises(ValueError):
            self.review("save",rows=[])
        self.assertFalse((self.path/"web").exists())

    def test_review_reverse(self):
        self.assertEqual(self.review("read", page=1, box=[270,300,30,85])["text"].splitlines()[0],"P27")

    def test_web_bad_reading(self):
        with self.assertRaises(ValueError):
            self.review("save",rows=[dict(page=1,id="A1",text="Cannot read")])
        self.assertFalse((self.path/"web").exists())

    def test_loopback(self):
        import review
        from http.client import HTTPConnection
        args = t.argparse.Namespace(mode="native", id=[], output=self.path/"http", master=None)
        server, url = review.server(self.doc,args)
        server.timeout = 3
        self.addCleanup(server.server_close)
        origin, key, _ = url.rsplit("/",2)

        def call(method, tail="", payload=None, source=origin):
            client = HTTPConnection(*server.server_address,timeout=5)
            client.request(method, "/"+key+"/"+tail, t.json.dumps(payload) if payload else None,
                           {"Origin":source,"Content-Type":"application/json"})
            server.handle_request()
            answer = client.getresponse()
            body = answer.read()
            client.close()
            return answer.status,body

        self.assertIn(b"Grid Takeoff", call("GET")[1])
        self.assertTrue(call("GET","1")[1].startswith(b"\x89PNG"))
        self.assertEqual(call("POST",source="null")[0],403)
        status, data = call("POST",payload=dict(op="find",page=1))
        self.assertEqual(status,200)
        rows = [dict(page=1,id="A1",text=text) for box,text in t.json.loads(data)["rows"]]
        self.assertEqual(call("POST",payload=dict(op="save",rows=rows))[0],200)
        self.assertEqual(t.load_workbook(self.path/"http/takeoff.xlsx").active["F6"].value,38)

