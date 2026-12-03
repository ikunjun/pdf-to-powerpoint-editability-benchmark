"""Read the PowerPoint objects relevant to the SlideFromPDF comparison.

Usage:
    python inspect_pptx.py slidefrompdf-output.pptx smallpdf-output.pptx

The script reads the saved presentation package. It does not test visual
fidelity or try editing and reopening the document.
"""

import argparse
import json
from pathlib import Path
import re
from zipfile import ZipFile
import xml.etree.ElementTree as ET

NAMESPACES = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
}
SLIDE = re.compile(r"ppt/slides/slide(\d+)\.xml")


def normalized(value):
    return " ".join(value.split()).casefold()


def paragraphs(element):
    return [
        normalized("".join(node.text or "" for node in paragraph.findall(".//a:t", NAMESPACES)))
        for paragraph in element.findall(".//a:p", NAMESPACES)
    ]


def inspect_file(path):
    with ZipFile(path) as archive:
        parts = []
        for member in archive.namelist():
            match = SLIDE.fullmatch(member)
            if match:
                parts.append((int(match[1]), member))
        if len(parts) != 4:
            raise ValueError(f"{path.name} must have the benchmark's four slides")
        objects = []
        for index, part in sorted(parts):
            root = ET.fromstring(archive.read(part))
            shapes = root.findall(".//p:sp", NAMESPACES)
            tables = root.findall(".//a:tbl", NAMESPACES)
            texts = [paragraph for shape in shapes for paragraph in paragraphs(shape)]
            table_cells = [
                paragraph
                for table in tables
                for cell in table.findall(".//a:tc", NAMESPACES)
                for paragraph in paragraphs(cell)
            ]
            objects.append({
                "slide": index,
                "text_shapes": sum(bool("".join(paragraphs(shape))) for shape in shapes),
                "native_tables": len(tables),
                "native_charts": len(root.findall(".//c:chart", NAMESPACES)),
                "pictures": len(root.findall(".//p:pic", NAMESPACES)),
                "benchmark_checks": {
                    1: {"editable_sentence": any("replace april with may." in paragraph for paragraph in texts)},
                    2: {"stock_42_in_native_table": "42" in table_cells},
                    3: {"chart_values_as_text": all(re.search(rf"\b{value}\b", " ".join(texts)) for value in (14, 23, 31))},
                    4: {"image_page_sentence_as_text": any("room 12 opens at nine." in paragraph for paragraph in texts)},
                }[index],
            })
    return {"file": path.name, "slides": objects}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("presentations", type=Path, nargs="+")
    args = parser.parse_args()
    print(json.dumps([inspect_file(path) for path in args.presentations], indent=2))


if __name__ == "__main__":
    main()
