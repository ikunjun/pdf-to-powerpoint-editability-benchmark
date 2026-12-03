# How to check what stayed editable after a PDF-to-PowerPoint conversion

Open the result and click on a number in a bar chart. If you can type a new number, you may have found an editable label. To find out whether the bar itself can update from data, you need to check for a different object.

SlideFromPDF maintains the test files used here and was one of the converters tested. AI assisted with the writing. The observations can be reproduced with the files below.

## Start with a PDF whose four pages test different things

The first page has a sentence you can select in the original PDF. The second has an inventory table. The third has a vector bar chart with labels 14, 23 and 31. The fourth is a single image. You can see the sentence “Room 12 opens at nine.” on that page, but the source PDF contains no selectable text there.

Use the same source file for every converter. Record its mode and date, then keep the exported slides before moving anything by hand. [Source PDF, Python script and release files](https://github.com/ikunjun/pdf-to-powerpoint-editability-benchmark/releases/tag/v1.0.0)

## Inspect the saved file

A PPTX is a ZIP package. Each slide has an XML part under `ppt/slides/`. The sample script uses Python’s standard library to read these parts. Run it with one or more output files from this benchmark.

```bash
python inspect_pptx.py pdf-to-powerpoint-benchmark-slidefrompdf.pptx
```

The script checks four kinds of evidence:

| Evidence in slide XML | What to check |
| --- | --- |
| Text in a PowerPoint shape, `p:sp` | Check that the expected sentence appears within the shape text. |
| A drawing table, `a:tbl` | Check that 42 appears inside a cell, where you can edit it as table content. |
| A chart reference, `c:chart` | Check whether the slide contains a native chart whose underlying values can be inspected. Text labels are counted separately. |
| A picture, `p:pic` | On the image-only page, look separately for the expected sentence in editable text. A picture and recovered text can coexist. |

This script checks the vocabulary and page order of this particular four-page file. For another deck, inspect the relevant slide parts and change the expected values to match its source.

## Open the deck, make a change and check it again

In WPS Presentation, open the SlideFromPDF output, click inside the stock cell in the Folders row and replace 42 with 57. Save a separate copy, close it, then reopen that copy. In the saved sample, 57 remained in the intended table cell, and the other table cell values stayed the same. [Saved PPTX with the edit](https://github.com/ikunjun/pdf-to-powerpoint-editability-benchmark/blob/main/table-edited-in-wps.pptx)

For a chart, try changing a data point in the chart editor and observe the bar. Editing a text label only changes the displayed number. For a scan, try selecting and editing the full expected sentence, then save and reopen to verify that the edit sticks.

## What we saw in the three downloaded decks

We ran the sample on December 3, 2026 using SlideFromPDF early access, Smallpdf Basic and iLovePDF standard. All three returned a native table and editable text labels for the chart numbers. We found no native chart in any of these files. Smallpdf and iLovePDF returned editable text for the image-only page. SlideFromPDF kept that page as an image.

This is one synthetic input. To choose a conversion workflow for your own slides, try a representative page from your document and repeat the edit you need to make. The original comparison includes the fixture, results table and limitations. [Full test and source PDF](https://slidefrompdf.top/guides/pdf-to-powerpoint-converter-test)
