a = int(input("Entrer le nombre d'employer de la boite : "))
ma_liste = []
for i in range(a):
 nom = input(f"Entrer le nom de l'employer {i+1} : ")
 pr = input(f"Entrer le prenom de l'employer {i+1} : ")
 salaire = int(input(f"Entrer le salaire de l'employer {i+1} : "))
 anc = int(input(f"Entrer l'anciennete de l'employer {i+1} : "))
 if anc < 2 :
  prime = salaire * 0
  salf = prime + salaire
 elif anc >2 and anc <5 :
  prime = (salaire * 5)/100
  salf = prime + salaire
 elif anc >5 and anc < 10 :
  prime = (salaire * 10)/100
  salf = prime + salaire
 else :
  prime = (salaire* 15)/100
  salf = prime + salaire
 ma_liste.append(salf)

print(ma_liste)