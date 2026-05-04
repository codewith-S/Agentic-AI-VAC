from reportlab.pdfgen import canvas
ad=canvas.Canvas("output2.pdf")
ad.drawString(150,400,"Hello, I am your assistant. How can I help you?")
ad.save()