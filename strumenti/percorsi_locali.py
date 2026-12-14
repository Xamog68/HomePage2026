"""Radice OneDrive del Mac; override esplicito via HOMEPAGE_ONEDRIVE."""
from pathlib import Path
import os

ONEDRIVE = Path(os.environ.get('HOMEPAGE_ONEDRIVE', str(
    Path.home() / 'Library/CloudStorage/OneDrive-UniversityofPisa'))).expanduser()
VIDEO = ONEDRIVE / 'VideoLezioni/Corsi_Universitari'
RECORDING = ONEDRIVE / 'Recording_Originali/Lezioni_Universitarie'
LIVE = ONEDRIVE / 'Live'
