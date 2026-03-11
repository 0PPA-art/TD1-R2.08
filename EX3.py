import sys
from pathlib import Path

if len(sys.argv) != 3:
    print("--> usage : extract_log.py nom_fichier.log mot_clé")
    sys.exit(1)

fichier = sys.argv[1]
mot_cle = sys.argv[2].upper()

if mot_cle not in ["ERROR", "WARNING", "INFO"]:
    print("Erreur : Le mot-clé doit être ERROR, WARNING ou INFO.")
    sys.exit(1)

f_path = Path(fichier).resolve()

if not f_path.exists():
    print("Erreur : Le fichier n'existe pas.")
    sys.exit(1)

if not f_path.is_file():
    print("Erreur : Ce n'est pas un fichier.")
    sys.exit(1)

compteur = 0
with open(f_path, mode='r') as file:
    for ligne in file:
        if mot_cle in ligne:
            compteur += 1

print(f"Le nombre de lignes contenant {mot_cle} est : {compteur}")