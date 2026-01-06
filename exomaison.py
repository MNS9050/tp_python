employer = int (input("Combien y'a t'il d'employer? \n"))
salaire = int(input("Entrer salaire :"))
anciennete = int(input("donner l'anciennete :"))
informations = []
salaireFinaux = []
for i in range (employer):
    nom =input("Entrer le nom de l'employer i:")
    prenom = input("Entrer le prenom de l'employer :")
    if anciennete < 2 : 
        print("Aucune prime")
    elif anciennete> 2 and anciennete < 5 :
        prime = (salaire*5)/100
    elif anciennete > 5 and anciennete < 10 :
        prime = (salaire*10)/100
    else :
        prime = (salaire*15)/100
    salaireFinal = salaire + prime
    informations.append ({"nom": nom, "prenom": prenom, "salaireFinal": salaireFinal, "anciennete": anciennete})
    salaireFinaux.append(salaireFinal)
for info in informations :
    print(f"Nom: {info['nom']}, Prenom: {info['prenom']}, Salaire Final: {info['salaireFinal']}, Anciennete: {info['anciennete']}")