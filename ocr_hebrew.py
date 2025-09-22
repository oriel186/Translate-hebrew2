import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io

# --- CONFIG ---
pdf_path = "האמנם ינוקא.pdf"   # chemin vers ton PDF
output_path = "output.txt"     # fichier texte avec l'OCR

# --- OCR ---
doc = fitz.open(pdf_path)
with open(output_path, "w", encoding="utf-8") as f:
    for i, page in enumerate(doc, start=1):
        # Rendre chaque page en image
        pix = page.get_pixmap(dpi=300)
        img = Image.open(io.BytesIO(pix.tobytes("png")))

        # OCR avec Tesseract (langue hébreu)
        text = pytesseract.image_to_string(img, lang="heb")

        f.write(f"--- Page {i} ---\n")
        f.write(text.strip() + "\n\n")

print(f"OCR terminé ✅ Texte sauvegardé dans {output_path}")
