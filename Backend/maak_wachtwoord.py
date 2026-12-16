import getpass
from authenticatie import hash_wachtwoord
from database.gebruikers import stel_wachtwoord_in

email = input("E-mailadres van de gebruiker: ").strip()
wachtwoord = getpass.getpass("Nieuw wachtwoord (minimaal 8 tekens): ")

if len(wachtwoord) < 8:
    raise SystemExit("Te kort.")
if wachtwoord != getpass.getpass("Herhaal wachtwoord: "):
    raise SystemExit("De wachtwoorden zijn niet gelijk.")

if stel_wachtwoord_in(email, hash_wachtwoord(wachtwoord)):
    print("Wachtwoord ingesteld.")
else:
    print("Geen gebruiker met dat e-mailadres.")