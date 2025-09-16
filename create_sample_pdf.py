from reportlab.pdfgen import canvas

def create_sample_pdf():
    c = canvas.Canvas("sample.pdf")
    c.drawString(100, 750, "Sample PDF Document")
    c.drawString(100, 730, "This is a test PDF for LangChain document loading.")
    c.drawString(100, 710, "LangChain makes it easy to work with various document formats.")
    c.save()

if __name__ == "__main__":
    create_sample_pdf()
    print("sample.pdf created successfully!")