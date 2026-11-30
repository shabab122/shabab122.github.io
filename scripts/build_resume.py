#!/usr/bin/env python3
"""Build the one-page, linked resume from docs/resume.json.

Optional authoring dependency: python3 -m pip install reportlab
The portfolio and GitHub Pages build do not need ReportLab.
"""
from argparse import ArgumentParser
from io import BytesIO
import json
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

try:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_LEFT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import Paragraph
except ImportError as error:
    raise SystemExit('Resume authoring requires ReportLab: python3 -m pip install reportlab') from error


ROOT = Path(__file__).resolve().parents[1]
NAVY = colors.HexColor('#173650')
INK = colors.HexColor('#20262b')
MUTED = colors.HexColor('#46515a')
WIDTH, HEIGHT = A4
MARGIN = 32
CONTENT_WIDTH = WIDTH - 2 * MARGIN


def link(label, url):
    return f'<link href={quoteattr(url)} color="#173650">{escape(label)}</link>'


def build(output):
    data = json.loads((ROOT / 'docs/resume.json').read_text(encoding='utf-8'))
    font_root = ROOT / 'docs/resume-fonts'
    pdfmetrics.registerFont(TTFont('ResumeSans', str(font_root / 'LiberationSans-Regular.ttf')))
    pdfmetrics.registerFont(TTFont('ResumeSans-Bold', str(font_root / 'LiberationSans-Bold.ttf')))
    pdfmetrics.registerFontFamily('ResumeSans', normal='ResumeSans', bold='ResumeSans-Bold')
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4, pageCompression=1)
    pdf.setTitle(f'{data["name"]} - Resume')
    pdf.setAuthor(data['name'])
    pdf.setSubject('Full Stack Development and AI Integration')
    body = ParagraphStyle('Body', fontName='ResumeSans', fontSize=9.1,
                          leading=11, textColor=INK, alignment=TA_LEFT)
    small = ParagraphStyle('Small', parent=body, fontSize=8.6, leading=10.5,
                           textColor=MUTED)
    project_heading = ParagraphStyle('Project', parent=body,
                                     fontName='ResumeSans-Bold', fontSize=9.5,
                                     leading=11.8, textColor=INK)
    y = HEIGHT - MARGIN

    def paragraph(text, style=body, gap=0):
        nonlocal y
        item = Paragraph(text, style)
        _, height = item.wrap(CONTENT_WIDTH, HEIGHT)
        if y - height < MARGIN:
            raise ValueError('Resume exceeds one page; shorten project descriptions before rebuilding.')
        item.drawOn(pdf, MARGIN, y - height)
        y -= height + gap

    def section(title):
        nonlocal y
        y -= 8
        pdf.setFillColor(NAVY)
        pdf.setFont('ResumeSans-Bold', 10)
        pdf.drawString(MARGIN, y - 10, title)
        pdf.setStrokeColor(NAVY)
        pdf.setLineWidth(0.6)
        pdf.line(MARGIN, y - 14, WIDTH - MARGIN, y - 14)
        y -= 20

    pdf.setFillColor(NAVY)
    pdf.setFont('ResumeSans-Bold', 22)
    pdf.drawString(MARGIN, y - 20, data['name'])
    pdf.setFillColor(MUTED)
    pdf.setFont('ResumeSans', 8.6)
    pdf.drawRightString(WIDTH - MARGIN, y - 5, data['phone'])
    pdf.drawRightString(WIDTH - MARGIN, y - 17, data['location'])
    y -= 30
    paragraph(' &nbsp;|&nbsp; '.join([
        link(data['email'], 'mailto:' + data['email']),
        link('Website', data['website']),
        link('GitHub', data['github']),
        link('LinkedIn', data['linkedin'])
    ]), small, gap=5)
    paragraph('<b>' + escape(data['headline']) + '</b>', body)

    section('EDUCATION')
    for index, item in enumerate(data['education']):
        pdf.setFillColor(INK)
        pdf.setFont('ResumeSans-Bold', 9.2)
        pdf.drawString(MARGIN, y - 9, item['institution'])
        pdf.setFont('ResumeSans', 8.8)
        pdf.drawRightString(WIDTH - MARGIN, y - 9, item['period'])
        y -= 12
        paragraph(escape(item['degree']))
        paragraph(escape(item['result']), gap=4 if index == 0 else 0)

    section('PROBLEM SOLVING')
    for item in data['problem_solving']:
        paragraph(link(item['label'], item['url']) + ' | ' + escape(item['detail']))

    section('TOOLS')
    for label, value in data['tools']:
        paragraph('<b>' + escape(label) + '</b> &nbsp; ' + escape(value))

    section('SELECTED PROJECTS')
    for index, item in enumerate(data['projects']):
        url = 'https://github.com/shabab122/' + item['repo']
        paragraph(escape(item['title']) + ' (' + link('GitHub', url) + ')', project_heading, gap=1)
        paragraph(escape(item['description']))
        paragraph('<b>Technologies:</b> ' + escape(item['technologies']), small,
                  gap=5 if index < len(data['projects']) - 1 else 0)

    pdf.showPage()
    pdf.save()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(buffer.getvalue())
    print(f'Built {output.relative_to(ROOT) if output.is_relative_to(ROOT) else output}: '
          f'1 A4 page; {len(data["projects"])} linked projects; bottom margin {y:.1f} pt.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'assets/Shabab_Ahmed_Resume.pdf')
    args = parser.parse_args()
    build(args.output.resolve())
