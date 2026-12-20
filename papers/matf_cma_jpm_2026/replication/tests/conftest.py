# free signals: https://194-242-56-10.sslip.io/m/gh
"""Expose the paper entry point during collection from the repository root."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
