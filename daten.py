"""Laden und lokales Speichern der Kursdaten von Yahoo Finance.

Die Rohdaten werden beim ersten Lauf mit yfinance heruntergeladen und als CSV
im Ordner ``data/`` gespeichert. Alle weiteren Läufe lesen diese Dateien, damit
die Ergebnisse reproduzierbar bleiben, auch wenn Yahoo Finance Werte nachträglich
korrigiert oder die yfinance-Schnittstelle sich ändert.
"""

import json
from pathlib import Path

import pandas as pd

DATA_DIR = Path("data")
QUELLEN_DATEI = DATA_DIR / "quellen.json"


def _lade_quellen() -> dict:
    if QUELLEN_DATEI.exists():
        return json.loads(QUELLEN_DATEI.read_text(encoding="utf-8"))
    return {}


def _download(ticker: str, start: str, end: str) -> pd.DataFrame:
    import yfinance as yf  # nur für einen neuen Abruf nötig

    df = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
    if df.empty:
        raise ValueError(f"Keine Daten für {ticker} geladen.")
    # Je nach yfinance-Version kommen die Spalten als MultiIndex (Feld, Ticker).
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df.columns.name = None
    df.index = pd.to_datetime(df.index)
    if df.index.tz is not None:
        df.index = df.index.tz_localize(None)
    df.index.name = "Date"
    return df


def lade_kurse(ticker: str, start: str, end: str, refresh: bool = False) -> pd.DataFrame:
    """Gibt die bereinigten Tagesdaten eines Tickers zurück.

    Liegt ``data/<ticker>.csv`` vor und ist ``refresh`` False, wird die Datei
    gelesen. Sonst werden die Daten neu abgerufen und gespeichert. ``end`` ist
    wie bei yfinance exklusiv. Der Index ist ein Datumsindex ohne Zeitzone.
    """
    datei = DATA_DIR / f"{ticker.lstrip('^')}.csv"
    quellen = _lade_quellen()

    if datei.exists() and not refresh:
        df = pd.read_csv(datei, index_col="Date", parse_dates=["Date"])
    else:
        df = _download(ticker, start, end)
        DATA_DIR.mkdir(exist_ok=True)
        df.to_csv(datei)
        quellen[ticker] = {
            "datei": datei.name,
            "abrufdatum": pd.Timestamp.now().strftime("%d.%m.%Y"),
            "start": start,
            "end_exklusiv": end,
        }
        QUELLEN_DATEI.write_text(json.dumps(quellen, indent=2, ensure_ascii=False), encoding="utf-8")

    abruf = quellen.get(ticker, {}).get("abrufdatum", "unbekannt")
    print(f"{ticker}: {len(df)} Handelstage, {df.index.min():%d.%m.%Y} bis {df.index.max():%d.%m.%Y} "
          f"(Abruf bei Yahoo Finance am {abruf}, Datei {datei})")
    return df
