from pypdf import PdfReader

bestand = input("Pad naar de PDF: ").strip().strip('"')
if not bestand:
    print("Je hebt geen pad ingevuld. Start het script opnieuw en plak het PDF-pad.")
    raise SystemExit

pdf = PdfReader(bestand)

print("Document:", bestand)
print("Aantal pagina's:", len(pdf.pages))
