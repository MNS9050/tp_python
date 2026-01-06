ma_liste = []
a = int(input("Combien etes vous dans le groupe? :"))
b = int(input("Entrer le prix du billet : "))
for i in range(a):
 age = int (input(f"Entrer l'age de la personne {i+1} : "))
 if age < 18 :
  prix = (b*50)/100
 elif age > 18 and age <25 :
  prix = (b*30)/100
 elif age >26 and age < 64 :
  prix = (b*30)/100
 else :
  prix = (b*40)/100
 ma_liste.append(prix)

print(ma_liste)