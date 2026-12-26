"""PERBAIKI.bat: hanya cerita yang gagal. Langkahnya sama persis dengan ANTREAN.bat."""
import os, runpy, sys
from pathlib import Path
os.environ['KENTONGAN_PERBAIKI'] = '1'; sys.path.insert(0, str(Path(__file__).parent)); runpy.run_path(str(Path(__file__).with_name('antrean.py')), run_name='__main__')
