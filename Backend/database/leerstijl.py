import math


def bouw_leerstijl_positie(onderdelen):
    """TMA: x = Pragmatisme, y = Orde & structuur, beide op schaal 1–9.

    Links is theoretisch (1), rechts praktisch (9); onder is creatief (1),
    boven gestructureerd (9). Bron: TMA Kandidaat-rapportage, paragraaf 8.2:
    https://psymind.nl/wp-content/uploads/2014/05/tmavoorbeeldrapport.pdf#page=16
    Ontbrekende, tegenstrijdige of ongeldige scores geven geen marker.
    """
    scores = {}
    for onderdeel in onderdelen:
        naam = " ".join(onderdeel["naam"].casefold().replace("&", " en ").split())
        if naam not in ("pragmatisme", "orde en structuur"):
            continue
        cijfer = onderdeel["cijfer"]
        if (isinstance(cijfer, bool) or not isinstance(cijfer, (int, float))
                or not math.isfinite(cijfer) or not 1 <= cijfer <= 9):
            return None
        if naam in scores and scores[naam] != cijfer:
            return None
        scores[naam] = cijfer

    if len(scores) != 2:
        return None

    x = scores["pragmatisme"]
    y = scores["orde en structuur"]
    horizontaal = ("In balans tussen theoretisch en praktisch" if x == 5
                   else "Meer theoretisch" if x < 5 else "Meer praktisch")
    verticaal = ("in balans tussen creatief en gestructureerd" if y == 5
                 else "meer creatief" if y < 5 else "meer gestructureerd")
    return {
        "pragmatisme": x,
        "orde_structuur": y,
        "cx": 63 + (x - 1) * 20,
        "cy": 223 - (y - 1) * 20,
        "omschrijving": f"{horizontaal}, {verticaal}.",
    }
