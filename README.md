# Aktienanalyse Microsoft (MSFT) vs. S&P 500 Total Return

Rendite- und Risikoanalyse der Microsoft-Aktie für den Zeitraum 2021-2025 mit Python, inklusive Benchmark-Vergleich mit dem S&P 500 Total Return Index.

Projekt im Rahmen der Weiterbildung **„Python und Data Science im Finanzwesen“** an der IU Internationale Hochschule (Kurs: Projekt Programmierung mit Python, 10/2026), bewertet mit 1,0.

> **English summary:** Return and risk analysis of Microsoft (MSFT) from 2021 to 2025 in Python, benchmarked against the S&P 500 Total Return index. Covers CAGR, volatility, maximum drawdown, historical VaR/CVaR, Sharpe and Sortino ratios with a time-varying risk-free rate (13-week T-bills), beta (full-period and rolling) and a calendar-year comparison. Result: Microsoft delivered the higher return (CAGR 18.4 % vs. 14.8 %), but the index had the better risk-adjusted return. Data is cached locally so the analysis is reproducible. Notebook and comments are in German.

## Leitfrage

Welche Rendite erzielte Microsoft, welches Risiko war damit verbunden und wie ist das Ergebnis gegenüber dem Markt einzuordnen?

## Ergebnisse

| Kennzahl | Microsoft | S&P 500 TR |
|---|---:|---:|
| CAGR (geometrische Jahresrendite) | 18,38 % | 14,84 % |
| Annualisierte durchschnittliche Rendite | 20,17 % | 15,28 % |
| Annualisierte Volatilität | 25,71 % | 16,96 % |
| Maximum Drawdown | −37,15 % | −24,49 % |
| Value at Risk (95 %, 1 Tag, historisch) | −2,64 % | −1,64 % |
| Sharpe Ratio (rf = ^IRX, Ø 3,22 %) | 0,66 | 0,71 |
| Sharpe Ratio (rf = 0 %, Robustheitsprüfung) | 0,78 | 0,90 |
| Sortino Ratio (rf = ^IRX) | 0,97 | 1,02 |

- Datenbasis: **1.255 gemeinsame Handelstage** (04.01.2021 bis 31.12.2025), keine fehlenden Werte
- Wertzuwachs des bereinigten Kurses: **+131,53 %**
- Korrelation der Tagesrenditen mit dem Markt: **0,76**, Beta: **1,15** (rollierend zwischen 0,91 und 1,40)
- Vorsprung von Microsoft nur 2021 (+25,2 PP) und 2023 (+31,9 PP). 2022, 2024 und 2025 lag der Index vorn
- Renditeverteilung nicht normalverteilt: Exzess-Kurtosis 3,23, Jarque-Bera-Test p < 0,001 (schlechtester Tag −7,72 %, bester Tag +10,13 %)
- CVaR (95 %, 1 Tag): −3,55 %, Kurs an 68,5 % der Handelstage über dem SMA 200

![Microsoft vs. S&P 500 Total Return, normierte Wertentwicklung](wertentwicklung.png)

**Fazit:** Microsoft erzielte die höhere Rendite, der S&P 500 TR das bessere Verhältnis von Rendite zu Risiko, nach Sharpe und Sortino, mit und ohne risikofreien Zinssatz.

## Vorgehen

1. **Daten beschaffen:** Yahoo Finance über `yfinance` (bereinigte Kurse, `^SP500TR` als Benchmark, `^IRX` als risikofreier Zinssatz). Die Rohdaten liegen als CSV in `data/`, damit jeder Lauf dieselben Zahlen liefert
2. **Qualität prüfen:** Zeitraum, Datentypen, fehlende Werte, Abgleich der Handelstage und Zeitzonen
3. **Kennzahlen berechnen:** Tages-, kumulative und geometrische Rendite (CAGR), Verteilung (Schiefe, Kurtosis, Jarque-Bera), Volatilität (gesamt und rollierend 30 Tage), Maximum Drawdown, VaR und CVaR, Sharpe und Sortino Ratio, Korrelation, Beta (gesamt und rollierend)
4. **Visualisieren und einordnen:** Kursverlauf mit SMA 50/200, Drawdown, Volatilität, normierte Wertentwicklung, Risiko-Rendite-Diagramm, Kalenderjahresvergleich

## Grenzen

Historische Kennzahlen sind keine Prognose. Die Analyse nutzt eine Datenquelle (Yahoo Finance). Bei einem neuen Abruf (`REFRESH_DATA = True`) können sich einzelne Werte durch Datenkorrekturen leicht verändern; ohne neuen Abruf rechnet das Notebook mit den gespeicherten Daten. `^IRX` ist als Diskontrendite notiert; der Unterschied zur anleiheäquivalenten Rendite ist für die Sharpe Ratio vernachlässigbar. Steuern, Transaktionskosten und Wechselkurseffekte für Euro-Anleger werden nicht berücksichtigt.

**Keine Anlageberatung.** Das Projekt dient ausschließlich Lern- und Demonstrationszwecken. / *Not investment advice.*

## Dateien

| Datei | Inhalt |
|---|---|
| `Microsoft_Aktienanalyse.ipynb` | Jupyter Notebook mit Code, Ausgaben und Grafiken (51 Code-Zellen, 11 Abbildungen) |
| `kennzahlen.py` | Funktionen für alle Kennzahlen (CAGR, Volatilität, Drawdown, VaR, CVaR, Sharpe, Sortino, Beta) |
| `daten.py` | Laden der Kursdaten: liest `data/`, ruft Yahoo Finance nur beim ersten Lauf oder mit `REFRESH_DATA = True` ab |
| `data/` | Gespeicherte Rohdaten (MSFT, ^SP500TR, ^IRX) und Abrufdatum in `quellen.json` |
| `Praesentation_Microsoft_Aktienanalyse.pdf` | Projektpräsentation (17 Folien inkl. Abbildungs- und Literaturverzeichnis) |
| `wertentwicklung.png` | Grafik: normierte Wertentwicklung (wird vom Notebook erzeugt) |
| `requirements.txt` | Python-Pakete mit getesteten Versionen |

## Ausführen

```bash
pip install -r requirements.txt
jupyter notebook Microsoft_Aktienanalyse.ipynb
```

Das Notebook liest die Daten aus `data/`. Für einen neuen Abruf bei Yahoo Finance in der ersten Code-Zelle `REFRESH_DATA = True` setzen.

## Werkzeuge

Python, pandas, NumPy, SciPy, Matplotlib, yfinance, Jupyter

## Lizenz

Code (Notebook, `kennzahlen.py`, `daten.py`): [MIT-Lizenz](LICENSE). Präsentation und Texte: © Ashraf Al Keilani. Kursdaten: Yahoo Finance, nur für nicht-kommerzielle Analysezwecke.

---

**Ashraf Al Keilani** | Hannover | [LinkedIn](https://www.linkedin.com/in/ashraf-al-keilani)
