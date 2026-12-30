montant = int(input("entrer le montant :"))
billets50 = montant // 50
billets20 = (montant % 50) // 20
pieces10 = (montant % 50 % 20) // 10
pieces5 = (montant  % 50 % 20 % 10) //5
pieces2 =(montant % 50 % 20 % 10 % 5) //2
pieces1 =  (montant % 50 % 20 % 10 % 5 % 2)
print(" Billets de 50 :" , billets50)
print("Billets de 20 :" , billets20)
print("Piéces de 10:" , pieces10)
print("Piéces de 5 :" , pieces5)
print("Piéces de 2 :" , pieces2)
print("Piéces de 1 :" , pieces1)