nombre_secret = 37
essais = 0
while True :
    nombre = int(input("entrez le nombre : "))
    essais += 1
    if nombre == nombre_secret :
        print(f"Bravo, trouvé en {essais} essais")
        break
    elif nombre < nombre_secret:
        print("Trop petit")
    elif nombre > nombre_secret:
        print("Trop grand")
