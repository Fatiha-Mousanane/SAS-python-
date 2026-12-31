def factorielle(n) :
    resultat = 1
    for x in range(1, n + 1 ) :
        resultat = resultat * x
    return resultat
print(factorielle(0))
print(factorielle(0))

def est_carre_parfait(nombre) :
    for i in range(nombre + 1) :
        if i * i == nombre :
         return True
    return False
print(est_carre_parfait(49))
print(est_carre_parfait(50))
    
