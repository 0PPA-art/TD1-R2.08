import sys
from pathlib import Path

if len(sys.argv) < 4:
    print("Erreur : Au minimum 4 arguments requis (fichier, nom, prénom, au moins une note).")
    sys.exit(1)

fichier = sys.argv[1]
nom = sys.argv[2].upper()
prenom = sys.argv[3].capitalize()

try:
    notes = [float(note) for note in sys.argv[4:]]
    if not notes:
        raise ValueError("Au moins une note requise.")
    moyenne = sum(notes) / len(notes)
except ValueError:
    print("Erreur : Les notes doivent être des nombres flottants.")
    sys.exit(1)

f_path = Path(fichier).resolve()

with open(f_path, mode='a', newline='') as file:
    file.write(f"{nom}, {prenom}, {round(moyenne, 1)}\n")

print(f"La moyenne de {prenom} {nom} a été mise dans {str(f_path)}")