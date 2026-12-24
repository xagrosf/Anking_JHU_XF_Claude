#!/usr/bin/env python3
"""Rebuild an oversized lecture PDF as text only. Usage: text_pdf.py in.pdf out.pdf
Needs pypdfium2 and reportlab. Figures are lost."""
import sys, textwrap
import pypdfium2 as pdfium
from reportlab.pdfgen import canvas

doc = pdfium.PdfDocument(sys.argv[1])
text = "\n".join(doc[i].get_textpage().get_text_range() for i in range(len(doc)))
if len(text.split()) < 50:
    sys.exit("almost no text: probably scanned, needs OCR")
c = canvas.Canvas(sys.argv[2], pageCompression=1)
y = 800
for line in text.splitlines():
    for part in textwrap.wrap(line.encode("latin-1", "replace").decode("latin-1"), 95):
        if y < 40:
            c.showPage(); y = 800
        c.drawString(40, y, part); y -= 14
c.save()
print("words", len(text.split()))
