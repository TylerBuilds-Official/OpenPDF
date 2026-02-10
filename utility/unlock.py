import os
import pymupdf
import fitz

def unlock(pdf_path: str, dest: str | None = None) -> None:
    if not os.path.isfile(pdf_path):
        raise FileNotFoundError(pdf_path)

    if dest is None:
        base, ext = os.path.splitext(pdf_path)
        dest = f"{base}_unlocked{ext}"

    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)

    with fitz.open(pdf_path) as doc:
        if doc.needs_pass:
            raise PermissionError("PDF requires a user password to open.")

        doc.save(dest, encryption=fitz.PDF_ENCRYPT_NONE)


def unlock_all(pdf_dir):
    for filename in os.listdir(pdf_dir):
        filepath = os.path.join(pdf_dir, filename)
        if os.path.isfile(filepath) and filename.lower().endswith('.pdf') and '_unlocked' not in filename.lower():
            unlock(filepath)
