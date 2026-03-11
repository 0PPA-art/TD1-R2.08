import sys

def test_io(args):
    """
    Vérifie les arguments d'entrée et les convertit.
    """
    if len(args) != 4:
        aide("Erreur : Exactement 3 arguments requis après le nom du script.")
        sys.exit(1)
    try:
        nb1 = float(args[1])
        op = args[2]
        nb2 = float(args[3])
    except ValueError:
        aide("Erreur : Les nombres doivent être des flottants.")
        sys.exit(1)
    return nb1, op, nb2

def calculer(nb1, op, nb2):
    """
    Effectue le calcul selon l'opérateur.
    """
    operateurs = ["+", "-", "x", "/", "//", "%"]
    if op not in operateurs:
        aide("Erreur : Opérateur invalide. Doit être +, -, x, /, // ou %.")
        sys.exit(1)
    if op == "+":
        return nb1 + nb2
    elif op == "-":
        return nb1 - nb2
    elif op == "x":
        return nb1 * nb2
    elif op == "/":
        if nb2 == 0:
            aide("Erreur : Division par zéro impossible.")
            sys.exit(1)
        return nb1 / nb2
    elif op == "//":
        if nb2 == 0:
            aide("Erreur : Division entière par zéro impossible.")
            sys.exit(1)
        return nb1 // nb2
    elif op == "%":
        if nb2 == 0:
            aide("Erreur : Modulo par zéro impossible.")
            sys.exit(1)
        return nb1 % nb2

def aide(msg_err):
    """
    Affiche le message d'erreur et l'usage.
    """
    print(msg_err)
    print("--> usage : calc.py nombre operateur nombre")

# Programme principal
nb1, op, nb2 = test_io(sys.argv)
resultat = calculer(nb1, op, nb2)
print(resultat)