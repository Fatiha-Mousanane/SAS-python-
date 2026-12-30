prix = float(input("entrez le prix au compteur :"))
heure = int(input("entrerz l'heure :"))
multip= (prix * 1.5)
if heure <0 or heure >23 or prix <0  :
    print("erreur")
elif heure <6 or heure >=20 :
    print(f"{multip:.2f} DH")
else :
    print(f"{prix:.2f}DH ")


   

