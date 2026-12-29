article = input("entrer l'article :")
prix = float(input("entrez le prix :"))
quantité = int(input("entrer la quantité :"))
remise = float(input("entrez la remise en % :"))
total = prix * quantité 
mantantremise = total * remise/100
a_payer = (total - mantantremise)
print("article :" , article)
print(f"prix : {prix:.2f}  prix")
print("quantité :" , quantité)
print(f"Remise en % : {mantantremise:.2f} DH" )
print(f"total :{total:.2f} DH" )
print(f"A payer :{a_payer:.2f} DH")