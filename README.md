# Grid Takeoff

This stage contains the available drawing functions, fictional fixtures and their regression checks. Use Python 3.14, install the pinned requirements and run `python -B -m unittest -v` and `python -B check.py -v`. Raster transcription checks require Tesseract 5 with English data. Use only synthetic examples. The case guides compare alternative behaviors. Some describe failure modes deliberately avoided by the current code.

1. [Native text](docs/1-native-text.md)
2. [Drawing receipts](docs/2-drawing-receipts.md)
3. [Image preparation](docs/3-image-preparation.md)
4. [Operator selection](docs/4-operator-selection.md)
5. [Page scope](docs/5-page-scope.md)
6. [Workbook](docs/6-workbook.md)
7. [Desktop recovery](docs/7-desktop-recovery.md)

## Command line

Run `python demo.py samples` then `python takeoff.py samples/native.pdf native-result`. Open native-result/takeoff.xlsx and check E8 for two clamps. Use `--help` for manual regions, drawing corrections and workbook options.
