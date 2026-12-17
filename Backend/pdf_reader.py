"""Helpers for extracting searchable text from uploaded PDF reports."""

from pypdf import PdfReader


def lees_pdf(bestand):
    """Return the text of each PDF page separately, keeping page boundaries."""
    reader = PdfReader(bestand)
    if reader.is_encrypted:
        raise ValueError("Dit PDF-bestand is beveiligd en kan niet worden uitgelezen.")

    paginas = [pagina.extract_text() or "" for pagina in reader.pages]
    if not any(pagina.strip() for pagina in paginas):
        raise ValueError("Er is geen selecteerbare tekst in dit PDF-bestand gevonden.")
    return paginas
