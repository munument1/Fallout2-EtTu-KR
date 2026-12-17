"""Repo-relative paths for the review tools.
ETTU_EN: folder of the English source text (dialog/game/cuts), default review/src/fo1in2/... (git-ignored)."""
import os
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
KR = ROOT / 'Fallout1in2/data/text/korean'
EN = Path(os.environ.get('ETTU_EN', ROOT / 'review/src/fo1in2/Fallout2/Fallout1in2/mods/fo1_base/text/english'))
OUT = ROOT / 'review/out'
