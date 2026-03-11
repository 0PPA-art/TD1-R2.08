import sys

if len(sys.argv) == 1:
    print(f"Aucun argument après le nom du script : {sys.argv[0]}")
else:
    for arg in sys.argv[1:]:
        print(f"---> {arg}")