"""Grafiken zur Vorlesung 6: Statisch unbestimmte Systeme.

Einstieg: erwärmter Stab an einer Feder (B06-1); Abzählen und Kochrezept; starrer Balken an zwei Stäben (B06-2);
Kasten an Seilen mit Führung; Zusammenfassung; Seminaraufgaben 6.1–6.4.
Aufruf:  python werkzeuge/grafiken_unbestimmt.py
Ergebnis: grafiken/unbestimmt/*.svg (Inkscape-Ebenen = Scroll-Schritte)
"""

import math
from pathlib import Path

from grafiken_grundlagen import GRAU, GRUEN, ROT, deckenlager, hinweis, kasten, punkt, rechter_winkel
from grafiken_mathematik import _decke, feder
from grafiken_spannung import BLAU, HELL, SCHWARZ, _aufgabe, feder_h, gestrichelt, rechteck, stab, stab_gelenkig, zahl
from tmzeichnen import (STRICH, Abbildung, balken, pfeil, polylinie, einspannung, festlager, kraft, kreis, linie, mass, streckenlast, text, winkelbogen)

ZIEL = Path(__file__).resolve().parent.parent / "grafiken" / "unbestimmt"
ZIEL.mkdir(parents=True, exist_ok=True)
WARM = "#f6d9c8"                                                       # erwärmter Stab


def fuehrung(x, y0, y1, seite):
    """Senkrechte Führung: Wand mit Schraffur und zwei Rollen zum Bauteil hin (seite: Wand links/rechts)."""
    s = -1 if seite == "links" else 1
    r = 5
    xw = x + s * 2 * r                                                  # Wandlinie hinter den Rollen
    teile = [einspannung(xw, (y0 + y1) / 2, y1 - y0 + 30, seite)]
    for yr in (y0 + 6, y1 - 6):
        teile.append(kreis(x + s * r, yr, r))
    return teile


# =====================================================================
# Einstieg (B06-1): erwärmter Stab an einer Feder
# Zahlen: l = 500 mm, A = 200 mm², E = 70 000 N/mm², α_T = 23e-6 1/K, ΔT = 60 K, c = 10 kN/mm
# =====================================================================
L_MM, A_MM2, E_NMM2, ALPHA, DT, C_NMM = 500, 200, 70000, 23e-6, 60, 10000
DL_T = ALPHA * DT * L_MM                                             # 0,69 mm
K_STAB = E_NMM2 * A_MM2 / L_MM                                       # 28 000 N/mm
F_N = DL_T * C_NMM * K_STAB / (C_NMM + K_STAB)                       # 5084 N
U_MM = F_N / C_NMM                                                   # 0,508 mm
DL_F = F_N / K_STAB                                                  # 0,182 mm


def _komma(v, n):
    return f"{v:.{n}f}".replace(".", ",")


def stab_feder():
    abb = Abbildung(1060, 660, "Einstieg: erwärmter Stab an einer Feder")
    x0, l, xw, h = 80, 330, 560, 30                                   # Wand links, Stablänge (px), Wand rechts
    xs = x0 + l
    px = 60 / DL_T                                                    # Verformungen stark vergrößert: 0,69 mm = 60 px

    def feder_mit_platte(e, xe, y, farbe=SCHWARZ):
        e.append(rechteck(xe, y - 18, xe + 7, y + 18, "#cfcfcf"))
        e.append(feder_h(xe + 7, xw, y, breite=18, windungen=6, farbe=farbe))

    # System
    y = 80
    e = abb.ebene("system", "System")
    e.append(einspannung(x0, y, 80, "links"))
    e.append(einspannung(xw, y, 80, "rechts"))
    e.append(rechteck(x0, y - h / 2, xs, y + h / 2, WARM))
    feder_mit_platte(e, xs, y)
    e.append(text((x0 + xs) / 2, y, "[Δ]T", SCHWARZ, 18))
    e.append(text((x0 + xs) / 2, y - h / 2 - 16, "E, A, α_T", GRUEN, 16))
    e.append(text((xs + xw) / 2 + 4, y - 30, "c", GRUEN, 18))
    e.append(mass(x0, y + h / 2, xs, y + h / 2, "l", abstand=-34))

    # Freikörperbild des Stabes
    y = 210
    e = abb.ebene("fkb", "Freikörperbild")
    e.append(rechteck(x0, y - h / 2, xs, y + h / 2, WARM))
    e.append(kraft(x0, y, 0, "F_A", laenge=50, label_seite=1))
    e.append(kraft(xs, y, 180, "F", laenge=50, label_seite=-1))
    e.append(hinweis(x0, y + 44, "eine Gleichung, zwei Unbekannte", groesse=14))

    # ① gedacht: frei erwärmt, Feder entfernt
    y = 330
    e = abb.ebene("frei", "Gedacht: frei erwärmt")
    e.append(einspannung(x0, y, 60, "links"))
    e.append(rechteck(x0, y - h / 2, xs, y + h / 2, "none", GRAU, STRICH["duenn"], strich="5 4"))
    e.append(rechteck(x0, y - h / 2, xs + DL_T * px, y + h / 2, WARM))
    e.append(mass(xs, y - h / 2, xs + DL_T * px, y - h / 2, "[Δ]l_T", abstand=16, aussen=True))
    e.append(hinweis(x0, y + 40, "gedacht ohne Feder: frei erwärmt, länger, ohne Kraft", groesse=14))

    # ② im Einbau: die Feder drückt das Stabende um Δl_F zurück
    y = 450
    e = abb.ebene("einbau", "Im Einbau")
    e.append(einspannung(x0, y, 60, "links"))
    e.append(einspannung(xw, y, 60, "rechts"))
    e.append(rechteck(x0, y - h / 2, xs, y + h / 2, "none", GRAU, STRICH["duenn"], strich="5 4"))
    e.append(rechteck(x0, y - h / 2, xs + U_MM * px, y + h / 2, WARM))
    e.append(rechteck(xs + U_MM * px, y - h / 2, xs + DL_T * px, y + h / 2, "none", GRAU, STRICH["duenn"], strich="2 3"))
    feder_mit_platte(e, xs + U_MM * px, y)
    e.append(mass(xs, y + h / 2, xs + U_MM * px, y + h / 2, "u", abstand=-16, aussen=True))
    e.append(mass(xs + U_MM * px, y - h / 2, xs + DL_T * px, y - h / 2, "[Δ]l_F", abstand=16, aussen=True))
    e.append(hinweis(x0, y + 46, "im Einbau: die Feder drückt das Stabende zurück", groesse=14))

    # Lage des Stabendes, vergrößert (1 mm = 400 px)
    xa, ys, sk = 120, 575, 400
    def X(mm):
        return xa + mm * sk
    e = abb.ebene("skala", "Lage des Stabendes")
    e.append(hinweis(xa - 40, ys - 42, "Lage des rechten Stabendes (vergrößert)", groesse=14))
    e.append(pfeil(xa, ys, X(0.82), ys, SCHWARZ, STRICH["normal"], (9, 6)))
    for k in range(9):
        e.append(linie(X(k / 10), ys - 5, X(k / 10), ys + 5, SCHWARZ, STRICH["duenn"]))
        if k % 2 == 0:
            e.append(zahl(X(k / 10), ys + 20, _komma(k / 10, 1), SCHWARZ, 12))
    e.append(zahl(X(0.82) + 8, ys + 5, "mm", SCHWARZ, 12, anker="start"))
    e.append(punkt(X(DL_T), ys, 4.5, GRAU))
    e.append(zahl(X(DL_T), ys - 14, "0,69 frei", GRAU, 12))
    e.append(punkt(X(U_MM), ys, 4.5, ROT))
    e.append(zahl(X(U_MM), ys - 14, "0,508", ROT, 12))
    e.append(mass(X(U_MM), ys + 30, X(DL_T), ys + 30, "[Δ]l_F", abstand=-22, aussen=True))

    # Grenzfälle: c → 0 und c → ∞, Kurve F(c)
    gx, l2, h2 = 640, 230, 22
    e = abb.ebene("grenzfaelle", "Grenzfälle")
    y = 80
    e.append(einspannung(gx, y, 50, "links"))
    e.append(rechteck(gx, y - h2 / 2, gx + l2 + 42, y + h2 / 2, WARM))
    e.append(rechteck(gx, y - h2 / 2, gx + l2, y + h2 / 2, "none", GRAU, STRICH["duenn"], strich="5 4"))
    e.append(text(gx + l2 + 60, y, "c → 0", GRUEN, 17, anker="start"))
    e.append(hinweis(gx, y + 32, "sehr weiche Feder: der Stab dehnt sich frei", groesse=14))
    y = 175
    e.append(einspannung(gx, y, 50, "links"))
    e.append(einspannung(gx + l2, y, 50, "rechts"))
    e.append(rechteck(gx, y - h2 / 2, gx + l2, y + h2 / 2, WARM))
    e.append(text(gx + l2 + 60, y, "c → ∞", GRUEN, 17, anker="start"))
    e.append(hinweis(gx, y + 32, "sehr steife Feder: Stab zwischen zwei Wänden", groesse=14))

    e = abb.ebene("kurve", "Kraft über Federsteifigkeit")
    kx, ky, bx, by = 680, 520, 290, 220                             # Ursprung, Breite, Höhe
    cmax, fmax = 100, 20                                            # kN/mm, kN
    def P(c, Fk):
        return kx + c / cmax * bx, ky - Fk / fmax * by
    e.append(pfeil(kx, ky, kx + bx + 20, ky, SCHWARZ, STRICH["normal"], (9, 6)))
    e.append(pfeil(kx, ky, kx, ky - by - 20, SCHWARZ, STRICH["normal"], (9, 6)))
    e.append(text(kx + bx + 24, ky + 5, "c", SCHWARZ, 16, anker="start"))
    e.append(text(kx - 8, ky - by - 22, "F", SCHWARZ, 16, anker="end"))
    for c in (0, 50, 100):
        e.append(linie(P(c, 0)[0], ky, P(c, 0)[0], ky + 5, SCHWARZ, STRICH["duenn"]))
        e.append(zahl(P(c, 0)[0], ky + 20, str(c), SCHWARZ, 12))
    e.append(zahl(kx + bx + 24, ky + 22, "kN/mm", SCHWARZ, 12, anker="start"))
    for Fk in (0, 10, 20):
        e.append(linie(kx - 5, P(0, Fk)[1], kx, P(0, Fk)[1], SCHWARZ, STRICH["duenn"]))
        e.append(zahl(kx - 9, P(0, Fk)[1] + 4, str(Fk), SCHWARZ, 12, anker="end"))
    e.append(zahl(kx + 10, ky - by - 22, "kN", SCHWARZ, 12, anker="start"))
    f_inf = K_STAB * DL_T / 1000                                    # 19,32 kN
    e.append(linie(kx, P(0, f_inf)[1], kx + bx, P(0, f_inf)[1], GRAU, STRICH["duenn"], strich="5 4"))
    e.append(zahl(kx + bx, P(0, f_inf)[1] - 8, f"{_komma(f_inf, 1)} kN (Wände)", GRAU, 12, anker="end"))
    pts = [P(c, DL_T * c * K_STAB / (c * 1000 + K_STAB)) for c in [i * 0.5 for i in range(201)]]
    e.append(polylinie(pts, ROT, STRICH["dick"]))
    pc = P(C_NMM / 1000, F_N / 1000)
    e.append(punkt(*pc, 4.5, ROT))
    e.append(zahl(pc[0] + 8, pc[1] + 18, "5,08 kN", ROT, 12, anker="start"))
    return abb.speichern(ZIEL / "stab-feder.svg")


# =====================================================================
# Statisch bestimmt oder unbestimmt? Abzählen; Kochrezept
# =====================================================================
ALPHA2 = math.atan(2.0)                                              # Stab 2: tan α = 2L / L


def _balken_staebe(e, xA, y, L, zwei=True, t=7):
    """Starrer Balken (Länge 2L) mit Festlager A rechts, Stab 1 senkrecht nach unten am linken Ende,
    optional Stab 2 von der Balkenmitte schräg nach oben zum Punkt C über A. Gibt die Punkte zurück."""
    xI, xII = xA - 2 * L, xA - L
    e.append(balken(xI, y, xA, y, dicke=2 * t))
    e.append(festlager(xA, y + t))
    e.append(stab_gelenkig(xI, y + t, xI, y + L, dicke=4))
    e.append(festlager(xI, y + L))
    if zwei:
        e.append(stab_gelenkig(xII, y - t, xA, y - 2 * L, dicke=4))
        e.append(deckenlager(xA, y - 2 * L))
    return xI, xII


def unbestimmt():
    abb = Abbildung(900, 640, "Statisch bestimmt oder unbestimmt")
    L = 90
    e = abb.ebene("bestimmt", "Statisch bestimmt")
    xA, y = 330, 240
    _balken_staebe(e, xA, y, L, zwei=False)
    e.append(kraft(xA - 2 * L, y - 7, -90, "F", laenge=46, label_seite=1))
    e.append(text(xA + 16, y + 30, "A", GRUEN, anker="start"))
    e.append(hinweis(60, 400, "Festlager und eine Stütze", groesse=15))
    e.append(text(60, 432, "a = 2 + 1 = 3", SCHWARZ, 17, anker="start"))

    e = abb.ebene("unbestimmt-sys", "Statisch unbestimmt")
    xA, y = 760, 240
    _balken_staebe(e, xA, y, L)
    e.append(kraft(xA - 2 * L, y - 7, -90, "F", laenge=46, label_seite=-1))
    e.append(text(xA + 16, y + 30, "A", GRUEN, anker="start"))
    e.append(hinweis(490, 400, "Festlager und zwei Stäbe", groesse=15))
    e.append(text(490, 432, "a = 2 + 1 + 1 = 4", SCHWARZ, 17, anker="start"))

    e = abb.ebene("rezept", "Kochrezept")
    schritte = [("① Statik", "Gleichgewicht am Freikörperbild"),
                ("② Kinematik", "Verträglichkeit der Verschiebungen"),
                ("③ Stoffgesetz", "Längenänderung je Stab"),
                ("④ Lösen", "fehlende Gleichung einsetzen")]
    for i, (t1, t2) in enumerate(schritte):
        x = 120 + i * 210
        e.append(kasten(x, 540, 190, 70, [t1, t2], fuellung="#fafafa", gr1=17, gr2=12))
        if i < 3:
            e.append(pfeil(x + 97, 540, x + 113, 540, SCHWARZ, STRICH["normal"], (8, 5)))
    return abb.speichern(ZIEL / "unbestimmt.svg")


# =====================================================================
# B06-2: starrer Balken an zwei Stäben (VL 2013 Teil 7 S. 5–9)
# =====================================================================
def balken_zwei_staebe():
    abb = Abbildung(1560, 700, "Starrer Balken an zwei Stäben")
    L, t = 150, 7
    xA, y = 470, 360
    xI, xII = xA - 2 * L, xA - L

    e = abb.ebene("system", "System")
    _balken_staebe(e, xA, y, L, t=t)
    e.append(kraft(xI, y - t, -90, "F", laenge=50, label_seite=-1))
    e.append(text(xA + 18, y + 34, "A", GRUEN, anker="start"))
    e.append(text(xI - 26, y + L + 6, "B", GRUEN, anker="end"))
    e.append(text(xA - 30, y - 2 * L - 4, "C", GRUEN, anker="end"))
    e.append(text(xI + 14, y + L / 2 + 22, "1", SCHWARZ, 16, anker="start", italic=False))
    e.append(text(xII + L / 2 - 16, y - L - 10, "2", SCHWARZ, 16, anker="end", italic=False))
    e.append(text(xI + 14, y + L / 2 + 48, "E A", GRUEN, 16, anker="start"))
    e.append(linie(xI + 128, y - 4, xI + 108, y - 34, "#444444", STRICH["duenn"]))
    e.append(hinweis(xI + 108, y - 44, "starr", anker="end"))
    e.append(mass(xI, y + t, xII, y + t, "L", abstand=-48))
    e.append(mass(xII, y + t, xA, y + t, "L", abstand=-48))
    e.append(mass(xI, y + t, xI, y + L, "L", abstand=-44))
    e.append(mass(xA, y, xA, y - 2 * L, "2L", abstand=-80))
    e.append(winkelbogen(xII, y - t, 40, 0, math.degrees(ALPHA2), "α"))

    # Freikörperbild (rechts oben)
    e = abb.ebene("fkb", "Freikörperbild")
    fI, fA, yf = 720, 1020, 200
    fII = (fI + fA) / 2
    e.append(balken(fI, yf, fA, yf, dicke=2 * t))
    e.append(kraft(fI, yf - t, -90, "F", laenge=50, label_seite=-1))
    e.append(kraft(fI, yf + t, -90, "F_{S1}", laenge=50, ziehend=True, label_seite=-1))
    e.append(kraft(fII, yf - t, math.degrees(ALPHA2), "F_{S2}", laenge=70, ziehend=True, label_seite=-1))
    e.append(kraft(fA, yf, 0, "F_{AH}", laenge=50, ziehend=True, label_seite=-1))
    e.append(kraft(fA, yf + t, 90, "F_{AV}", laenge=50, label_seite=-1))
    e.append(winkelbogen(fII, yf - t, 30, 0, math.degrees(ALPHA2), "α"))
    e.append(hinweis(fI, yf + 100, "Stabkräfte als Zug angesetzt", groesse=14))

    # Kinematik (rechts unten): Drehung um A, stark vergrößert
    e = abb.ebene("kinematik", "Verschiebungen")
    kI, kA, yk = 720, 1020, 470
    kII = (kI + kA) / 2
    phi = math.radians(10)
    def dreh(x):
        r = kA - x
        return kA - r * math.cos(phi), yk + r * math.sin(phi)
    pI, pII = dreh(kI), dreh(kII)
    e.append(balken(kI, yk, kA, yk, dicke=2 * t))
    e.append(polylinie([(kA, yk), pI], ROT, 2.4, strich="8 4"))
    e.append(festlager(kA, yk + t))
    for xx, pp, lab in ((kI, pI, "u_1"), (kII, pII, "u_2")):
        e.append(pfeil(xx, yk, xx, pp[1], GRUEN, STRICH["dick"], (9, 6)))
        e.append(text(xx - 10, pp[1] - 2, lab, GRUEN, 16, anker="end"))
        e.append(punkt(*pp, 3.5, ROT))
    e.append(winkelbogen(kA, yk, 110, 180, 180 + math.degrees(phi), ""))
    e.append(text(kA - 124, yk + 14, "φ", GRUEN, 16))
    e.append(text(kA + 18, yk + 34, "A", GRUEN, anker="start"))
    e.append(text(kI, yk - 18, "I", SCHWARZ, 15, italic=False))
    e.append(text(kII, yk - 18, "II", SCHWARZ, 15, italic=False))
    e.append(hinweis(kI, yk + 120, "Drehung um A, stark vergrößert: u_1 = 2 u_2".replace("_1", "₁").replace("_2", "₂"), groesse=14))

    # Projektion von u_2 auf die Achse von Stab 2 (Ausschnitt am Punkt II)
    e = abb.ebene("projektion", "Projektion auf Stab 2")
    cx, cy = 1340, 420
    ux, uy = math.cos(ALPHA2), -math.sin(ALPHA2)                        # Richtung zu C (SVG)
    e.append(linie(cx - 110 * ux, cy - 110 * uy, cx + 190 * ux, cy + 190 * uy, "#9a9a9a", 5))
    e.append(text(cx + 150 * ux + 14, cy + 150 * uy, "[zu C]", "#666666", 14, anker="start", italic=False))
    e.append(punkt(cx, cy, 4.5, SCHWARZ))
    du = 110
    e.append(pfeil(cx, cy, cx, cy + du, GRUEN, STRICH["dick"], (10, 7)))
    e.append(text(cx + 10, cy + du - 4, "u_2", GRUEN, 16, anker="start"))
    proj = du * math.sin(ALPHA2)
    px, py = cx - proj * ux, cy - proj * uy
    e.append(linie(cx, cy + du, px, py, GRAU, STRICH["duenn"], strich="3 3"))
    e.append(pfeil(cx, cy, px, py, ROT, STRICH["dick"], (10, 7)))
    e.append(text(px - 12, py + 2, "[Δ]L_2", ROT, 17, anker="end"))
    nx, ny = (cx - px) / math.hypot(cx - px, cy + du - py), (cy + du - py) / math.hypot(cx - px, cy + du - py)
    e.append(rechter_winkel(px, py, ux, uy, nx, ny))
    e.append(winkelbogen(cx, cy, 44, -90, -90 - (90 - math.degrees(ALPHA2)), ""))
    e.append(text(cx + 10, cy + 40, "90° − α", GRUEN, 13, anker="start"))
    e.append(hinweis(cx - 160, cy + du + 60, "Ausschnitt am Anschluss von Stab 2", groesse=14))
    return abb.speichern(ZIEL / "balken-zwei-staebe.svg")


# =====================================================================
# Kasten an Seilen mit Führung (VL 2013 Teil 7 S. 9–11)
# =====================================================================
def kasten_seile():
    abb = Abbildung(1180, 560, "Kasten an drei Seilen")
    s = 4.0                                                            # 1 cm = 4 px
    xl, xr, yb, hb = 140, 520, 400, 90
    x2, x1, x3 = 210, 330, 470
    y1d, y2d = yb - 60 * s, yb - 30 * s
    e = abb.ebene("system", "System")
    e.append(_decke(x1, y1d, 80))
    e.append(_decke(x2, y2d, 80))
    e.append(stab_gelenkig(x2, y2d, x2, yb, dicke=3))
    e.append(stab_gelenkig(x1, y1d, x1, yb, dicke=3))
    e.append(rechteck(xl, yb, xr, yb + hb, HELL))
    for tt in fuehrung(xl, yb, yb + hb, "links") + fuehrung(xr, yb, yb + hb, "rechts"):
        e.append(tt)
    # Seil 3 über eine feste Rolle zum Gegengewicht
    rx, ry, rr = x3 + 48, y1d + 50, 48
    e.append(_decke(rx, y1d, 70))
    e.append(linie(rx, y1d, rx, ry, SCHWARZ, 2))
    e.append(kreis(rx, ry, rr, SCHWARZ, "#e6e6e6", STRICH["normal"]))
    e.append(punkt(rx, ry, 3.2))
    e.append(linie(x3, ry, x3, yb, SCHWARZ, 1.8))
    e.append(linie(rx + rr, ry, rx + rr, ry + 150, SCHWARZ, 1.8))
    e.append(rechteck(rx + rr - 22, ry + 150, rx + rr + 22, ry + 190, "#cfcfcf"))
    e.append(kraft(rx + rr, ry + 190, -90, "F_G", laenge=46, ziehend=True, label_seite=-1))
    e.append(kraft((xl + xr) / 2 + 40, yb + hb / 2 - 26, -90, "F", laenge=52, ziehend=True, label_seite=1))
    e.append(mass(x2, y2d, x2, yb, "L_2", abstand=40))
    e.append(mass(x1, y1d, x1, yb, "L_1", abstand=-40))
    e.append(text(x2 - 10, y2d + 40, "2", SCHWARZ, 16, anker="end", italic=False))
    e.append(text(x1 + 10, y1d + 60, "1", SCHWARZ, 16, anker="start", italic=False))
    e.append(text(x3 - 10, yb - 40, "3", SCHWARZ, 16, anker="end", italic=False))
    e.append(hinweis(xl + 10, yb + hb - 12, "starr, seitlich geführt", groesse=13))

    # Freikörperbild
    e = abb.ebene("fkb", "Freikörperbild")
    fx0, fx1, fy = 640, 900, 300
    e.append(rechteck(fx0, fy, fx1, fy + 70, HELL))
    for xx, lab in ((fx0 + 50, "F_{S2}"), (fx0 + 140, "F_{S1}"), (fx0 + 230, "F_G")):
        e.append(kraft(xx, fy, 90, lab, laenge=60, ziehend=True, label_seite=1))
    e.append(kraft(fx0 + 150, fy + 70, -90, "F", laenge=55, ziehend=True, label_seite=1))
    e.append(hinweis(fx0, fy + 170, "Führung: nur waagerechte Kräfte", groesse=14))

    # Verträglichkeit: beide Seile gleich lang verlängert
    e = abb.ebene("vertraeglich", "Gleiche Verlängerung")
    vx0, vy, d = 960, 330, 26
    for xx, yd in ((1000, vy - 220), (1100, vy - 110)):
        e.append(_decke(xx, yd, 50))
        e.append(linie(xx, yd, xx, vy + d, SCHWARZ, 2))
    e.append(rechteck(vx0, vy, 1150, vy + 22, "none", GRAU, STRICH["duenn"], strich="5 4"))
    e.append(rechteck(vx0, vy + d, 1150, vy + d + 22, HELL))
    e.append(mass(vx0, vy, vx0, vy + d, "[Δ]L", abstand=-30, aussen=True))
    e.append(text(vx0 + 95, vy + 90, "[Δ]L_1 = [Δ]L_2", SCHWARZ, 17))
    return abb.speichern(ZIEL / "kasten-seile.svg")


# =====================================================================
# Zusammenfassung: sechs Kacheln
# =====================================================================
def zusammenfassung():
    W, H, rand = 300, 170, 15
    abb = Abbildung(3 * W + 4 * rand, 2 * H + 3 * rand, "Zusammenfassung: statisch unbestimmte Systeme")

    def kachel(e, spalte, zeile, titel, zeilen):
        x, y = rand + spalte * (W + rand), rand + zeile * (H + rand)
        e.append(polylinie([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], "#c8c8c8", 1.2, "#fafafa",
                           schliessen=True))
        e.append(text(x + 14, y + 26, f"[{titel}]", SCHWARZ, 17, anker="start", italic=False))
        for k, z in enumerate(zeilen):
            e.append(text(x + W / 2, y + 78 + 30 * k, z, ROT, 17))

    e = abb.ebene("k-erkennen", "Erkennen")
    kachel(e, 0, 0, "Erkennen", ["3n < a + z", "[mehr Unbekannte als Gleichungen]"])
    e = abb.ebene("k-rezept", "Kochrezept")
    kachel(e, 1, 0, "Kochrezept", ["[① Statik  ② Kinematik]", "[③ Stoffgesetz  ④ Lösen]"])
    e = abb.ebene("k-stoff", "Stoffgesetz")
    kachel(e, 2, 0, "Längenänderung", ["[Δ]l = N l / (E A) + α_T [Δ]T l"])
    e = abb.ebene("k-kinematik", "Kinematik")
    kachel(e, 0, 1, "Verträglichkeit", ["[kleine Winkel: Tangente]", "[Δ]L = u [cos] ∠(u, [Stab])"])
    e = abb.ebene("k-waerme", "Wärmespannung")
    kachel(e, 1, 1, "Behinderte Wärmedehnung", ["σ = −E α_T [Δ]T"])
    e = abb.ebene("k-steifigkeit", "Steifigkeit")
    kachel(e, 2, 1, "Steifigkeit verteilt", ["[die steifere Seite trägt mehr]", "c = E A / l"])
    return abb.speichern(ZIEL / "zusammenfassung.svg")


# 6.1  Erwärmter Stab zwischen zwei Wänden (aus Vorlesung 5 übernommen)
def aufgabe_6_1():
    abb, e = _aufgabe("Aufgabe 6.1", 600, 200)
    x0, x1, y, h = 90, 500, 80, 30
    e.append(einspannung(x0, y, 80, "links"))
    e.append(einspannung(x1, y, 80, "rechts"))
    e.append(rechteck(x0, y - h / 2, x1, y + h / 2, WARM))
    e.append(text((x0 + x1) / 2, y, "[Δ]T", SCHWARZ, 18))
    e.append(text(x0 + 70, y, "d", GRUEN, 17))
    e.append(mass(x0, y + h / 2, x1, y + h / 2, "l", abstand=-34))
    return abb.speichern(ZIEL / "aufgabe-6-1.svg")


# 6.2  Starrer Balken an zwei Seilen, seitlich geführt (Fortsetzung von Aufgabe 5.6)
def aufgabe_6_2():
    abb, e = _aufgabe("Aufgabe 6.2", 640, 470)
    x1, x2, y1d, y2d, yb, hb = 170, 470, 45, 195, 345, 34
    e.append(_decke(x1, y1d, 80))
    e.append(_decke(x2, y2d, 80))
    e.append(stab_gelenkig(x1, y1d, x1, yb, dicke=3))
    e.append(stab_gelenkig(x2, y2d, x2, yb, dicke=3))
    xl, xr = x1 - 80, x2 + 80
    e.append(rechteck(xl, yb, xr, yb + hb, HELL))
    for t in fuehrung(xl, yb, yb + hb, "links") + fuehrung(xr, yb, yb + hb, "rechts"):
        e.append(t)
    e.append(kraft((x1 + x2) / 2, yb, -90, "F", laenge=50, label_seite=1))
    e.append(mass(x1, y1d, x1, yb, "L_1", abstand=-40))
    e.append(mass(x2, y2d, x2, yb, "L_2", abstand=40))
    e.append(text(x1 + 12, (y1d + yb) / 2 - 40, "[Seil 1]", SCHWARZ, 15, anker="start", italic=False))
    e.append(text(x1 + 12, (y1d + yb) / 2 - 14, "A_1", GRUEN, 16, anker="start"))
    e.append(text(x2 - 12, (y2d + yb) / 2 - 14, "[Seil 2]", SCHWARZ, 15, anker="end", italic=False))
    e.append(text(x2 - 12, (y2d + yb) / 2 + 12, "A_2", GRUEN, 16, anker="end"))
    e.append(mass(x1, yb + hb, (x1 + x2) / 2, yb + hb, "b/2", abstand=-30))
    e.append(mass((x1 + x2) / 2, yb + hb, x2, yb + hb, "b/2", abstand=-30))
    e.append(hinweis((x1 + x2) / 2 + 30, yb + hb / 2 + 5, "starr", groesse=13))
    return abb.speichern(ZIEL / "aufgabe-6-2.svg")


# 6.3  Abgesetzter Stab zwischen zwei Wänden mit Spiel, erwärmt (Götz 2.2.4)
def aufgabe_6_3():
    abb, e = _aufgabe("Aufgabe 6.3", 640, 210)
    x0, xm, x1, spiel, y = 70, 330, 500, 26, 90
    h1, h2 = 50, 36
    e.append(einspannung(x0, y, 84, "links"))
    e.append(einspannung(x1 + spiel, y, 84, "rechts"))
    e.append(rechteck(x0, y - h1 / 2, xm, y + h1 / 2, WARM))
    e.append(rechteck(xm, y - h2 / 2, x1, y + h2 / 2, WARM))
    e.append(text((x0 + xm) / 2, y, "E A_1", GRUEN, 17))
    e.append(text((xm + x1) / 2, y, "E A_2", GRUEN, 17))
    e.append(text((x0 + x1) / 2, y - h1 / 2 - 18, "[Δ]T", SCHWARZ, 18))
    e.append(mass(x0, y + h1 / 2, xm, y + h1 / 2, "l_1", abstand=-34))
    e.append(mass(xm, y + h2 / 2, x1, y + h2 / 2, "l_2", abstand=-41))
    e.append(mass(x1, y + h2 / 2, x1 + spiel, y + h2 / 2, "d", abstand=-41, aussen=True))
    return abb.speichern(ZIEL / "aufgabe-6-3.svg")


# 6.4  Starrer Träger auf Festlager, Feder und Stab, Streckenlast (Götz 2.2.5)
def aufgabe_6_4():
    abb, e = _aufgabe("Aufgabe 6.4", 620, 430)
    xB, xC, xD, y, t = 90, 300, 510, 200, 8
    yC, yS = 340, 70                                                    # Fußpunkt der Feder, Aufhängung des Stabes
    e.append(balken(xB, y, xD, y, dicke=2 * t))
    e.append(festlager(xB, y + t, label="B", label_pos=(-26, 10)))
    e.append(feder(xC, y + t, yC, breite=18, windungen=7))
    e.append(festlager(xC, yC, label="C", label_pos=(-26, 12)))
    e.append(stab_gelenkig(xD, yS, xD, y - t, dicke=4))
    e.append(deckenlager(xD, yS))
    e.append(text(xD + 14, y - t + 22, "D", GRUEN, anker="start"))
    e.append(streckenlast(xB, xD, y - t, 34, label="q", label_rechts=False))
    e.append(text(xC + 16, (y + yC) / 2 + 6, "c", GRUEN, 17, anker="start"))
    e.append(text(xD - 14, (yS + y) / 2 - 10, "E, A", GRUEN, 16, anker="end"))
    e.append(mass(xD, yS, xD, y, "l", abstand=44))
    e.append(mass(xB, yC + 30, xC, yC + 30, "a", abstand=-20))
    e.append(mass(xC, yC + 30, xD, yC + 30, "a", abstand=-20))
    e.append(linie(xB + 128, y + 4, xB + 108, y + 38, "#444444", STRICH["duenn"]))   # Hinweisstrich auf den Träger
    e.append(hinweis(xB + 108, y + 52, "starr", anker="end"))
    return abb.speichern(ZIEL / "aufgabe-6-4.svg")


if __name__ == "__main__":
    for fn in (stab_feder, unbestimmt, balken_zwei_staebe, kasten_seile, zusammenfassung, aufgabe_6_1, aufgabe_6_2, aufgabe_6_3, aufgabe_6_4):
        print(fn())
