durée = int(input("entrez la durée en secondes :"))
h = durée // 3600
min = (durée  % 3600 )//60
s = durée  %  60
print(h ,"h" , min, "min" , s ,"s")

