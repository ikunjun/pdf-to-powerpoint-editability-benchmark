# PDF-to-PowerPoint editability benchmark

[简体中文复测指南](README.zh-CN.md)

This test uses one four-page synthetic PDF. Each page tests a different part of a deck: selectable text, a table, chart labels and values, or a raster image containing text. We build SlideFromPDF, one of the three tools in the recorded comparison.

## Repeat the test

1. Download [the source PDF](pdf-to-powerpoint-benchmark.pdf) and convert it with the tools and modes you want to compare.
2. Save the PPTX files. Run the following command with Python 3 to inspect slide objects. The script uses the Python standard library.

   ```sh
   python inspect_pptx.py pdf-to-powerpoint-benchmark-slidefrompdf.pptx
   ```

3. In your slide editor, try changing the test sentence on slide 1 and the stock value on slide 2. Check whether the chart values on slide 3 are separate text objects and whether the editor offers chart data. On slide 4, try selecting only the sentence within the picture. Save a copy, close it, then reopen it to verify each edit.

The bundled [SlideFromPDF output](pdf-to-powerpoint-benchmark-slidefrompdf.pptx) contains editable text, a native table, and editable chart labels as text. It contains no native chart and leaves the image-only fourth page as a picture. [Recorded object counts](object-results.json) cover SlideFromPDF, Smallpdf, and iLovePDF in the modes used in the original run. The other converters' output files can be recreated from the source PDF.

The XML checks count object types and look for test phrases. Use a presentation editor to judge visual fidelity and verify that a specific edit is possible.

[Read the full methodology and WPS Presentation results on SlideFromPDF.](https://slidefrompdf.top/guides/pdf-to-powerpoint-converter-test)

## Saved table edit

In WPS Presentation, we changed the stock value for Folders on slide 2 from 42 to 57, saved a separate PPTX, closed it, and reopened it. The new value persisted in the native table; the other cells kept their values.

[Download the saved copy](table-edited-in-wps.pptx) · [Watch the Mandarin short](https://www.youtube.com/shorts/KjhVuVIT2_I)

[Step-by-step guide to checking editable PowerPoint objects](check-editable-powerpoint-objects.md)

## Classroom example

[Download the paper bridge lesson exercise](https://github.com/ikunjun/pdf-to-powerpoint-editability-benchmark/releases/tag/classroom-v1.0.0) for a two-slide classroom handoff. Open slide 2 in WPS Presentation and change the native table cell from 8 to 10 minutes. The original PDF, both PPTX files and WPS screenshots are included.
