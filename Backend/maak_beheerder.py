"""Maakt een beheerder aan, of stelt een nieuw wachtwoord in voor een bestaande gebruiker.

Draai dit in dezelfde map als main.py:  python maak_beheerder.py
"""
import getpass

from authenticatie import hash_wachtwoord
from database.gebruikers import get_gebruiker_op_email, maak_gebruiker, stel_wachtwoord_in

email = input("E-mailadres: ").strip()
bestaand = get_gebruiker_op_email(email)

if bestaand:
    print(f"Er bestaat al een gebruiker met dit e-mailadres ({bestaand['naam']}, rol: {bestaand['rol']}).")
    print("Alleen het wachtwoord wordt vervangen; de rol blijft zoals hij is.")
    naam = bestaand["naam"]
else:
    naam = input("Naam van de nieuwe beheerder: ").strip()
    if not naam:
        raise SystemExit("Een naam is verplicht.")

wachtwoord = getpass.getpass("Wachtwoord (minimaal 8 tekens): ")
if len(wachtwoord) < 8:
    raise SystemExit("Te kort.")
if len(wachtwoord.encode("utf-8")) > 72:
    raise SystemExit("Te lang (maximaal 72 tekens).")
if wachtwoord != getpass.getpass("Herhaal wachtwoord: "):
    raise SystemExit("De wachtwoorden zijn niet gelijk.")

wachtwoord_hash = hash_wachtwoord(wachtwoord)
if bestaand:
    stel_wachtwoord_in(email, wachtwoord_hash)
    print("Wachtwoord ingesteld.")
else:
    maak_gebruiker(naam, email, "admin", wachtwoord_hash)
    print("Beheerder aangemaakt.")