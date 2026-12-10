import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="Erwärmter Stab an einer Feder")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    ROT, BLAU, GRUEN, GRAU = "#d40000", "#0050b4", "#006414", "#c8c8c8"
    WARM, RAND = "#f6d9c8", "#6b5a40"
    plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "stix", "font.size": 11})
    return BLAU, GRAU, GRUEN, RAND, ROT, WARM, mo, np, plt


@app.cell
def _(mo):
    mo.md(r"""
    # Erwärmter Stab an einer Feder

    Ein Stab ($l = 500$ mm, $A = 200$ mm²) ist links eingespannt und stützt sich rechts über eine Feder mit der
    Steifigkeit $c$ an einer Wand ab. Er wird um $\Delta T$ erwärmt. Die Verträglichkeit
    $F/c = \alpha_\mathrm{T}\,\Delta T\,l - F\,l/(EA)$ liefert die Kraft $F$.

    > Sagen Sie **vorher** voraus: Verdoppelt sich die Kraft, wenn Sie die Feder doppelt so steif machen?
    > Was passiert bei einer sehr weichen und bei einer sehr steifen Feder?
    > Welcher Stab bekommt bei gleicher Erwärmung die größere Spannung, Aluminium oder Stahl?
    > Bleibt das so, wenn die Feder sehr steif ist?
    """)
    return


@app.cell
def _(mo):
    STUFEN = [0, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 10000]
    c = mo.ui.slider(steps=STUFEN, value=10, label=r"Federsteifigkeit $c$ in kN/mm", show_value=True)
    dT = mo.ui.slider(0, 100, step=5, value=60, label=r"Erwärmung $\Delta T$ in K", show_value=True)
    werkstoff = mo.ui.dropdown(["Aluminium", "Stahl"], value="Aluminium", label="Werkstoff")
    mo.hstack([c, dT, werkstoff], justify="start", gap=2)
    return c, dT, werkstoff


@app.cell
def _(BLAU, GRAU, GRUEN, RAND, ROT, WARM, c, dT, mo, np, plt, werkstoff):
    _l, _A = 500.0, 200.0
    _E, _alpha = {"Aluminium": (70000.0, 23e-6), "Stahl": (210000.0, 12e-6)}[werkstoff.value]
    _k = _E * _A / _l                                   # Steifigkeit des Stabes in N/mm
    _dlT = _alpha * dT.value * _l                        # freie Wärmedehnung in mm
    _c = c.value * 1000.0                                # N/mm
    _F = _dlT * _c * _k / (_c + _k) if _c > 0 else 0.0   # N
    _u = _F / _c if _c > 0 else _dlT
    _sig = -_F / _A
    _Fmax = _k * _dlT                                    # Stab zwischen zwei Wänden

    def _m(v, n=2):                                      # Zahl mit Dezimalkomma (Formel, ohne Abstand)
        return f"{v:.{n}f}".replace(".", "{,}")

    _fig, (_ax, _ax2) = plt.subplots(2, 1, figsize=(9, 6.4), gridspec_kw={"height_ratios": [1, 1.25]})
    # Skizze: Verformung stark vergrößert (1 mm = 3 Längeneinheiten der Skizze)
    _s, _L, _xw = 3.0, 10.0, 16.0
    _ax.add_patch(plt.Rectangle((0, 1.6), _L, 0.5, fc="none", ec=GRAU, lw=1, ls="--"))
    _ax.add_patch(plt.Rectangle((0, 1.6), _L + _s * _dlT, 0.5, fc=WARM, ec=RAND, lw=0.8, alpha=0.45))
    _ax.text(0, 2.35, "gedacht ohne Feder: frei erwärmt", fontsize=10)
    _ax.add_patch(plt.Rectangle((0, 0.4), _L + _s * _u, 0.5, fc=WARM, ec=RAND, lw=0.8))
    _ax.text(0, 1.15, "im Einbau", fontsize=10)
    _xe = _L + _s * _u
    _n = 14
    _xs = np.linspace(_xe + 0.2, _xw - 0.2, 2 * _n + 1)
    _ys = 0.65 + 0.22 * np.array([0] + [(-1) ** i for i in range(2 * _n - 1)] + [0])
    _ax.plot([_xe, _xe + 0.2], [0.65, 0.65], color="k", lw=1)
    _ax.plot(_xs, _ys, color="k" if _c > 0 else GRAU, lw=1)
    for _x0 in (0, _xw):
        _ax.plot([_x0, _x0], [0.2, 1.1] if _x0 else [0.2, 2.3], color="k", lw=2.5)
    if _F > 0:
        _ax.annotate("", xy=(_xe, 0.65), xytext=(_xe + 1.6, 0.65), arrowprops=dict(arrowstyle="-|>", color=ROT, lw=2))
    _ax.plot([_L, _L], [0.25, 0.35], color=GRUEN, lw=1)
    _ax.annotate("", xy=(_xe, 0.3), xytext=(_L, 0.3), arrowprops=dict(arrowstyle="-|>", color=GRUEN, lw=1))
    _ax.text((_L + _xe) / 2, 0.02, rf"$u = {_m(_u, 3)}$ mm", color=GRUEN, ha="center", fontsize=10)
    _ax.set_xlim(-0.5, 16.5); _ax.set_ylim(-0.1, 2.6); _ax.axis("off")

    # Kraft über der Federsteifigkeit
    _cc = np.linspace(0, 200, 401) * 1000.0
    _ax2.plot(_cc / 1000, _dlT * _cc * _k / (_cc + _k) / 1000, color=ROT, lw=2.2)
    _ax2.axhline(_Fmax / 1000, color=GRAU, lw=1, ls="--")
    _ax2.text(198, _Fmax / 1000, "Stab zwischen zwei Wänden", color="#666666", ha="right", va="bottom", fontsize=9)
    if c.value <= 200:
        _ax2.plot([c.value], [_F / 1000], "o", color=ROT, ms=7)
    _ax2.set_xlim(0, 200); _ax2.set_ylim(0, max(_Fmax / 1000 * 1.15, 1))
    _ax2.set_xlabel("Federsteifigkeit $c$ in kN/mm"); _ax2.set_ylabel("Kraft $F$ in kN")
    _ax2.grid(color=GRAU, lw=0.3)
    _fig.tight_layout()

    _txt = (rf"Freie Wärmedehnung $\Delta l_\mathrm{{T}} = {_m(_dlT, 3)}$ mm. "
            rf"Kraft $F = {_m(_F / 1000)}$ kN, Spannung $\sigma = {_m(_sig, 1)}$ N/mm², "
            rf"Stabende verschiebt sich um $u = {_m(_u, 3)}$ mm. "
            rf"Zum Vergleich zwei Wände: $\sigma = -E\,\alpha_\mathrm{{T}}\,\Delta T = {_m(-_E * _alpha * dT.value, 1)}$ N/mm².")
    mo.vstack([_fig, mo.md(_txt)])
    return


if __name__ == "__main__":
    app.run()
