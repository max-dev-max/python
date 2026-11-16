"""Vérifie qu'un script produit exactement la sortie de référence.

Usage : python verifier_sortie.py ma_version.py
"""
import os
from pathlib import Path
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
script = sys.argv[1] if len(sys.argv) > 1 else "legacy.py"
env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
r = subprocess.run([sys.executable, script, "notes.csv"], capture_output=True, encoding="utf-8", env=env)
if r.returncode != 0:
    print(f"{script} s'est arrêté sur une erreur :")
    print(r.stderr)
    sys.exit(1)

attendu = Path("sortie_attendue.txt").read_text(encoding="utf-8").splitlines()
obtenu = r.stdout.splitlines()
for i in range(max(len(attendu), len(obtenu))):
    a = attendu[i] if i < len(attendu) else "(rien)"
    b = obtenu[i] if i < len(obtenu) else "(rien)"
    if a != b:
        print(f"Différence à la ligne {i + 1} :")
        print(f"  attendu : {a}")
        print(f"  obtenu  : {b}")
        sys.exit(1)
print("Sortie identique à sortie_attendue.txt")
