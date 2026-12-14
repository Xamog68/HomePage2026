"""Accesso comune ai dati effettivamente attivi dei JS (richiede Node.js)."""
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]

def leggi_corsi():
    p = subprocess.run(['node', str(ROOT/'strumenti'/'leggi-corsi.js')],
                       check=True, capture_output=True, text=True, encoding='utf-8')
    return json.loads(p.stdout)

def url_lezione(corso, dati, formato):
    cartella = {'avi': 'Avi', 'pdf': 'Pdf'}[formato]
    numero = str(dati[0]).zfill(corso['cifre'])
    return f"{corso['base']}{corso['archivio']}/{cartella}/{corso['prefisso']}{numero}.{formato}"
