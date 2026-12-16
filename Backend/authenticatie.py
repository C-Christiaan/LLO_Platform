import bcrypt
from database.gebruikers import get_gebruiker_op_email

_DUMMY_HASH = bcrypt.hashpw(b"dummy-wachtwoord", bcrypt.gensalt())


def _bytes(wachtwoord: str) -> bytes:
    # bcrypt kijkt alleen naar de eerste 72 bytes
    return wachtwoord.encode("utf-8")[:72]


def hash_wachtwoord(wachtwoord: str) -> str:
    return bcrypt.hashpw(_bytes(wachtwoord), bcrypt.gensalt()).decode("utf-8")


def controleer_login(email: str, wachtwoord: str):
    """Geeft de gebruiker (dict) terug als e-mail en wachtwoord kloppen, anders None."""
    gebruiker = get_gebruiker_op_email(email.strip())
    # Ook bij een onbekend e-mailadres rekenen we een hash na, zodat de wachttijd gelijk is
    opgeslagen = gebruiker["wachtwoord_hash"].encode("utf-8") if gebruiker else _DUMMY_HASH
    try:
        klopt = bcrypt.checkpw(_bytes(wachtwoord), opgeslagen)
    except ValueError:  # bijvoorbeeld een ongeldige hash zoals 'testhash'
        klopt = False
    return gebruiker if (gebruiker and klopt) else None