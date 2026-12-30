note = float(input("entrez votre note :"))
if note >20 or note <0 :
    print("note invalide")
elif note >=16 :
    print (" très bien")
elif note >= 14 :
    print("Bien")
elif note >= 12 :
    print("Assez bien")
elif note >= 10 :
    print("Passable")
else :
    print("Non admis ")