import argparse
from pathlib import Path
import re

def calculer(nb1, op, nb2):
    """
    Effectue le calcul basé sur l'opérateur fourni.
    """
    if op == '+':
        return nb1 + nb2
    elif op == '-':
        return nb1 - nb2
    elif op == 'x':
        return nb1 * nb2
    elif op == '/':
        if nb2 == 0:
            raise ValueError("Division par zéro impossible.")
        return nb1 / nb2
    elif op == '//':
        if nb2 == 0:
            raise ValueError("Division entière par zéro impossible.")
        return nb1 // nb2
    elif op == '%':
        if nb2 == 0:
            raise ValueError("Modulo par zéro impossible.")
        return nb1 % nb2
    else:
        raise ValueError("Opérateur invalide.")

def aide(msg_err):
    """
    Affiche un message d'erreur et l'usage.
    """
    print(msg_err)
    print("--> usage : calculPars.py nombre operateur nombre [-v] [-f nom_fichier.txt]")

# Création du parser
parser = argparse.ArgumentParser(description="Mini-calculatrice en ligne de commande.")

# Arguments positionnels obligatoires
parser.add_argument("nb1", type=float, help="Premier nombre")
parser.add_argument("op", type=str, help="Opérateur : +, -, x, /, //, %")
parser.add_argument("nb2", type=float, help="Deuxième nombre")

# Arguments facultatifs
parser.add_argument("-v", "--verbose", action="store_true", help="Mode verbose : affiche le détail du calcul")
parser.add_argument("-f", "--file", type=str, help="Nom du fichier .txt où ajouter le calcul détaillé")

# Analyse des arguments
args = parser.parse_args()

if args.file and not re.match(r".+\.txt$", args.file):
    aide("Erreur : Le fichier doit être un .txt.")
    exit(1)

try:
    # Calcul
    resultat = calculer(args.nb1, args.op, args.nb2)

    # Détail du calcul
    detail = f"{args.nb1} {args.op} {args.nb2} = {resultat}"

    # Affichage
    if args.verbose:
        print(detail)
    else:
        print(resultat)

    # Écriture dans le fichier si spécifié
    if args.file:
        f_path = Path(args.file).resolve()
        with open(f_path, mode='a', newline='') as file:
            file.write(detail + "\n")
        print(f"Calcul ajouté à {str(f_path)}")

except ValueError as e:
    aide(str(e))
    exit(1)