from django.shortcuts import render, redirect
from .models import UploadedPDF
from pypdf import PdfReader
import pytesseract
from pdf2image import convert_from_path

# Set Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def upload_pdf(request):
    if request.method == "POST" and request.FILES.get("file"):
        pdf_file = request.FILES.get("file")
        obj = UploadedPDF.objects.create(file=pdf_file)

        reader = PdfReader(obj.file.path)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        # OCR fallback
        if not text.strip():
            images = convert_from_path(
                obj.file.path,
                poppler_path=r"C:\Users\Ishaaq\OneDrive\Documents\VIT\DSA\python\POPPLER\poppler-25.12.0\Library\bin"
            )
            for img in images:
                text += pytesseract.image_to_string(img)

        obj.extracted_text = text
        obj.save()

        return render(request, "result.html", {"text": text,"pdf_id": obj.id})

    return render(request, "upload.html")


def history(request):
    all_pdfs = UploadedPDF.objects.all().order_by('-uploaded_at')
    return render(request, "history.html", {"pdfs": all_pdfs})