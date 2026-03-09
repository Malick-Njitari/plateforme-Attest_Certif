#!/usr/bin/env python
"""
Compile .po files to .mo files using polib
"""
import polib
import os
from pathlib import Path

# Get the directory where this script is located
script_dir = Path(__file__).resolve().parent

def compile_po_to_mo(po_file, mo_file):
    """Convert a .po file to a .mo file"""
    po = polib.pofile(po_file)
    po.save_as_mofile(mo_file)
    print(f"✓ Compiled {po_file} -> {mo_file}")

# Compile French translations
fr_po = script_dir / 'locale' / 'fr' / 'LC_MESSAGES' / 'django.po'
fr_mo = script_dir / 'locale' / 'fr' / 'LC_MESSAGES' / 'django.mo'
compile_po_to_mo(str(fr_po), str(fr_mo))

# Compile English translations
en_po = script_dir / 'locale' / 'en' / 'LC_MESSAGES' / 'django.po'
en_mo = script_dir / 'locale' / 'en' / 'LC_MESSAGES' / 'django.mo'
compile_po_to_mo(str(en_po), str(en_mo))

print("\nAll translations compiled successfully!")
