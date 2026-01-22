from reportlab.pdfgen import canvas

c = canvas.Canvas("قاموس العلامات المسمارية.pdf")
c.drawString(100, 750, "قاموس العلامات المسمارية")
c.drawString(100, 730, "AN: إله")
c.drawString(100, 710, "LUGAL: ملك")
c.drawString(100, 690, "EN: سيد")
c.save()