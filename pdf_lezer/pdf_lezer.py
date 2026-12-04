import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="lloPlatform"
)

print("Verbinding succesvol!")

try:
    from pypdf import PdfReader  # type: ignore[import-not-found]
except ModuleNotFoundError:
    print("De module 'pypdf' is niet geïnstalleerd. Installeer deze met: python -m pip install pypdf")
    raise SystemExit(1)

bestand = input("Pad naar de PDF: ").strip().strip('"')
if not bestand:
    print("Je hebt geen pad ingevuld. Start het script opnieuw en plak het PDF-pad.")
    raise SystemExit(1)

pdf = PdfReader(bestand)

print("Document:", bestand)
print("Aantal pagina's:", len(pdf.pages))
