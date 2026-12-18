from pypdf import PdfReader


bestand = input("Pad naar de PDF: ").strip().strip('"')
if not bestand:
    print("Je hebt geen pad ingevuld.")
    raise SystemExit(1)

try:
    pdf = PdfReader(bestand)
except Exception as fout:
    print(f"PDF openen mislukt: {fout}")
    raise SystemExit(1) from fout

print("Document:", bestand)
print("Aantal pagina's:", len(pdf.pages))