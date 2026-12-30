volume = int(input("entrez le volume en m³ :"))
if volume < 0 :
    print("erreur")
elif volume <= 6 :
    print(f"{volume * 2 :.2f} DH")
elif volume <=20 :
    print(f"{6 * 2 +(volume - 6) * 5 :.2F} DH")
else :
    print(f"{6 * 2 + 14 * 5 +(volume - 20)* 8 :.2F} DH")

