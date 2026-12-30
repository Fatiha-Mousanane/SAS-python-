hauteur = int(input("entrez la hauteur du sapin :"))
for x in range(1, hauteur +1) :
    espace = hauteur - x
    etoile = 2 * x -1 
    print(" " * espace+ "*" * etoile)