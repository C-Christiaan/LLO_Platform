import math

MIDDEN_X, MIDDEN_Y = 430, 380
BINNEN = 56.5
RING_STAP = 20
RING_DIKTE = 17
HALVE_GAP = 0.75
LABEL_STRAAL = 250

# Kleuren per groep. Onbekende groepen krijgen een kleur uit RESERVE.
GROEP_KLEUREN = {
    "emotionele balans": "#ee7552",
    "motieven": "#f8b500",
    "sociale talenten": "#aecd45",
    "beïnvloedende talenten": "#d0408c",
    "leidinggevende talenten": "#4fb47c",
    "organisatorische talenten": "#0083c8",
}
RESERVE = ["#8e44ad", "#16a085", "#7f8c8d", "#c0392b"]


def _punt(straal, graden):
    h = math.radians(graden)
    return MIDDEN_X + straal * math.sin(h), MIDDEN_Y - straal * math.cos(h)


def _ring_pad(ring, begin, eind):
    binnen = BINNEN + RING_STAP * (ring - 1)
    buiten = binnen + RING_DIKTE
    bx, by = _punt(buiten, begin)
    ex, ey = _punt(buiten, eind)
    ix, iy = _punt(binnen, eind)
    jx, jy = _punt(binnen, begin)
    return (f"M{bx:.1f} {by:.1f}A{buiten:g} {buiten:g} 0 0 1 {ex:.1f} {ey:.1f}"
            f"L{ix:.1f} {iy:.1f}A{binnen:g} {binnen:g} 0 0 0 {jx:.1f} {jy:.1f}Z")


def bouw_radar(onderdelen):
    """onderdelen: lijst met naam, cijfer en groep, in de volgorde van de database."""
    n = len(onderdelen)
    if n == 0:
        return {"sectoren": [], "legenda": []}

    stap = 360 / n
    half = stap / 2 - HALVE_GAP
    kleuren, legenda, sectoren = {}, [], []

    for i, o in enumerate(onderdelen):
        groep = o["groep"]
        if groep not in kleuren:
            kleur = GROEP_KLEUREN.get(groep.lower().strip())
            if kleur is None:
                kleur = RESERVE[len(kleuren) % len(RESERVE)]
            kleuren[groep] = kleur
            legenda.append({"naam": groep, "kleur": kleur})

        cijfer = max(0, min(9, int(o["cijfer"])))
        midden = i * stap
        lx, ly = _punt(LABEL_STRAAL, midden)
        s = math.sin(math.radians(midden))

        sectoren.append({
            "naam": o["naam"],
            "cijfer": cijfer,
            "kleur": kleuren[groep],
            "paden": [_ring_pad(r, midden - half, midden + half) for r in range(1, cijfer + 1)],
            "label_x": round(lx, 1),
            "label_y": round(ly + 4, 1),
            "anchor": "middle" if abs(s) < 0.01 else ("start" if s > 0 else "end"),
        })
    return {"sectoren": sectoren, "legenda": legenda}