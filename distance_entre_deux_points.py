x1= float(input("entrez la valeur de x1 :"))
y1= float(input("entrez la valeur de y1 :"))
x2= float(input("entrez la valeur de x2 :"))
y2= float(input("entrez la valeur de y2 :"))
import math
g = (x2 - x1)**2 + (y2 - y1)**2 
distance = math.sqrt(g)
print(f"distance: {distance:.2f}")