a = int(input("Combien etes vous dans le groupe? : "))
b = int(input("entrer le prix d'un billet : "))
malist = []
total = 0
for i in range(a):
    nom = input(f"entrer le nom de la personne {i+1}  : ")
    ag = int(input("entrer son age : "))
    if ag < 18 :
        red = (b * 50)/100
    elif ag >= 18 and ag <= 25 :
        red = (b * 30)/100
    elif ag >= 26 and ag<= 64 :
        red = (b * 10)/100
    else :
        red = (b * 40)/100
 
total = total + red 
        
malist.append(red)
print(f"Le prix total est {total}")
