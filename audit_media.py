#!/usr/bin/env python3
"""Compatibilita' con il vecchio comando: usa il verificatore canonico."""
from pathlib import Path
import runpy
import sys

if __name__ == '__main__':
    strumenti = Path(__file__).resolve().parent / 'strumenti'
    sys.path.insert(0, str(strumenti))
    runpy.run_path(str(strumenti / 'verifica_lezioni.py'), run_name='__main__')
