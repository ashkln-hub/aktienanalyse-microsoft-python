"""Rendite- und Risikokennzahlen auf Basis täglicher Kurs- und Renditereihen.

Konventionen:
- Renditen sind einfache (diskrete) Tagesrenditen, z. B. 0.01 = 1 %.
- Annualisierung mit 252 Handelstagen pro Jahr.
- Verlustkennzahlen (Maximum Drawdown, VaR, CVaR) werden als negative Renditen
  ausgewiesen, z. B. VaR = -0.0264 bedeutet einen Verlust von 2,64 %.
"""

import numpy as np
import pandas as pd
from scipy import stats

HANDELSTAGE = 252


def de(wert: float, stellen: int = 2) -> str:
    """Formatiert eine Zahl im deutschen Format, z. B. 1234.5 -> '1.234,50'."""
    return f"{wert:,.{stellen}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def de_prozent(wert: float, stellen: int = 2) -> str:
    """Formatiert einen Dezimalwert als Prozentangabe, z. B. 0.1838 -> '18,38 %'."""
    return f"{de(wert * 100, stellen)} %"


def annualisierte_rendite(renditen: pd.Series, tage: int = HANDELSTAGE) -> float:
    """Arithmetisches Mittel der Tagesrenditen, hochgerechnet auf ein Jahr."""
    return renditen.mean() * tage


def annualisierte_volatilitaet(renditen: pd.Series, tage: int = HANDELSTAGE) -> float:
    """Standardabweichung der Tagesrenditen, skaliert mit der Wurzel aus 252."""
    return renditen.std() * np.sqrt(tage)


def cagr(kurse: pd.Series, tage: int = HANDELSTAGE) -> float:
    """Geometrische Jahresrendite zwischen erstem und letztem Kurs.

    Die Laufzeit in Jahren ist die Zahl der Tagesrenditen geteilt durch 252.
    """
    jahre = (len(kurse) - 1) / tage
    return (kurse.iloc[-1] / kurse.iloc[0]) ** (1 / jahre) - 1


def drawdown(kurse: pd.Series) -> pd.Series:
    """Prozentualer Abstand zum bis dahin höchsten Kurs (0 oder negativ)."""
    return kurse / kurse.cummax() - 1


def var_historisch(renditen: pd.Series, niveau: float = 0.95) -> float:
    """Historischer Value at Risk: empirisches (1 - niveau)-Quantil der Renditen."""
    return renditen.quantile(1 - niveau)


def var_parametrisch(renditen: pd.Series, niveau: float = 0.95) -> float:
    """Value at Risk unter Normalverteilungsannahme (gleiches Mittel und gleiche Streuung)."""
    return renditen.mean() + stats.norm.ppf(1 - niveau) * renditen.std()


def cvar_historisch(renditen: pd.Series, niveau: float = 0.95) -> float:
    """Conditional VaR: durchschnittliche Rendite an den Tagen bis zum VaR-Quantil."""
    grenze = var_historisch(renditen, niveau)
    return renditen[renditen <= grenze].mean()


def sharpe_ratio(renditen: pd.Series, rf_jahr: float, tage: int = HANDELSTAGE) -> float:
    """(annualisierte Rendite - durchschnittlicher risikofreier Zins) / annualisierte Volatilität."""
    return (annualisierte_rendite(renditen, tage) - rf_jahr) / annualisierte_volatilitaet(renditen, tage)


def sortino_ratio(renditen, rf_jahr, tage: int = HANDELSTAGE) -> float:
    """Annualisierte Überrendite geteilt durch die annualisierte Downside Deviation.

    ``rf_jahr`` ist ein risikofreier Jahreszins, als Zahl oder als Reihe mit
    einem Wert je Handelstag.
    """
    ueberrendite = np.asarray(renditen) - np.asarray(rf_jahr) / tage
    downside_deviation = np.sqrt((np.minimum(ueberrendite, 0) ** 2).mean()) * np.sqrt(tage)
    return ueberrendite.mean() * tage / downside_deviation


def beta(renditen: pd.Series, markt: pd.Series) -> float:
    """Kovarianz mit dem Markt geteilt durch die Varianz des Marktes."""
    return renditen.cov(markt) / markt.var()


def rollierendes_beta(renditen: pd.Series, markt: pd.Series, fenster: int = HANDELSTAGE) -> pd.Series:
    """Beta über ein gleitendes Fenster von ``fenster`` Handelstagen."""
    return renditen.rolling(fenster).cov(markt) / markt.rolling(fenster).var()
