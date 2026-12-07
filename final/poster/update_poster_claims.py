"""Update wording and the full-report QR in the original editable poster."""
import argparse
import copy
import subprocess
from pathlib import Path
from zipfile import ZipFile

from lxml import etree

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
SLIDE = "ppt/slides/slide1.xml"
RELATIONSHIPS = "ppt/slides/_rels/slide1.xml.rels"

# These lines were fitted at 22 pt in the source's 10.2-inch columns.
CORRECTED_LINES = {
    186: (
        "SVM and DistilBERT disagreed on 303 WELFake items. Ensemble",
        "accuracy on those items was 87.13%. Calibration error rose",
        "from 0.018 on WELFake to 0.255 on FakeNewsNet.",
    ),
    189: (
        "The NewsCLIPpings specialist scored 51.04% vs 51.41% zero-shot.",
        "On VERITE, the MMFakeBench-tuned model reached 35.06% vs",
        "34.67% zero-shot. Adding images changed frozen VERITE accuracy",
        "by −0.2 pp (95% interval: −3.6 to +3.1).",
    ),
    172: (
        "The text ensemble fell below both external majority baselines, broader",
        "training improved held-out GenImage AUC, and fine-tuning raised",
        "MMFakeBench macro-F1 with inputs held fixed. Next, test on newly",
        "collected sources and let models abstain when evidence is uncertain.",
    ),
}


def shape_by_id(slide, shape_id):
    return slide.xpath(f'.//p:cNvPr[@id="{shape_id}"]/../..', namespaces=NS)[0]


def replace_lines(shape, lines):
    body = shape.find("p:txBody", NS)
    paragraphs = body.findall("a:p", NS)
    layout = paragraphs[0]
    for paragraph in paragraphs:
        body.remove(paragraph)
    for line in lines:
        paragraph = copy.deepcopy(layout)
        paragraph.find("a:r/a:t", NS).text = line
        body.append(paragraph)
    extent = shape.find("p:spPr/a:xfrm/a:ext", NS)
    extent.set("cy", str(round((25.74 * len(lines) + 1.44) * 12700)))


def rel_by_id(relationships, rel_id):
    return next(rel for rel in relationships if rel.get("Id") == rel_id)


def patch(source, target, report_url):
    if source.resolve() == target.resolve():
        raise ValueError("Use a separate output file")
    with ZipFile(source) as original:
        slide = etree.fromstring(original.read(SLIDE))
        relations = etree.fromstring(original.read(RELATIONSHIPS))
        for shape_id, lines in CORRECTED_LINES.items():
            replace_lines(shape_by_id(slide, shape_id), lines)
        # Share the space recovered from the shorter conclusion with the next
        # two sections, leaving the contact block and QR in place.
        for shape_id, inches in ((173, 0.9), (174, 0.9), (175, 0.45), (176, 0.45)):
            offset = shape_by_id(slide, shape_id).find("p:spPr/a:xfrm/a:off", NS)
            offset.set("y", str(int(offset.get("y")) - round(inches * 914400)))
        qr = shape_by_id(slide, 179).find("p:blipFill/a:blip", NS)
        image = rel_by_id(relations, qr.get(f'{{{NS["r"]}}}embed'))
        qr_path = f"ppt/{image.get('Target').removeprefix('../')}"
        click = shape_by_id(slide, 180).find(".//a:hlinkClick", NS)
        hyperlink = rel_by_id(relations, click.get(f'{{{NS["r"]}}}id'))
        hyperlink.set("Target", report_url)
        qr_image = subprocess.check_output(
            ["qrencode", "-l", "M", "-m", "4", "-s", "18", "-o", "-", report_url]
        )
        replacements = {
            SLIDE: etree.tostring(slide, xml_declaration=True, encoding="UTF-8", standalone=True),
            RELATIONSHIPS: etree.tostring(
                relations, xml_declaration=True, encoding="UTF-8", standalone=True
            ),
            qr_path: qr_image,
        }
        with ZipFile(target, "w") as updated:
            for entry in original.infolist():
                updated.writestr(entry, replacements.get(entry.filename, original.read(entry)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("report_url")
    args = parser.parse_args()
    patch(args.source, args.target, args.report_url)
