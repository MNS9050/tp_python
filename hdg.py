solde = 1000  # On commence avec 1000€
continuer = True

while continuer:
    print("\n--- MENU ATM ---")
    print("1. Vérifier le solde")
    print("2. Dépôt")
    print("3. Retrait")
    print("4. Quitter")
    
    choix = input("Choisissez une option : ")
    
    if choix == "1":
        print(f"Votre solde actuel est de : {solde}€")
        
    elif choix == "2":
        # Logique de dépôt
        montant_depot = float(input("Entrez le montant à déposer : "))
        if montant_depot > 0:
            solde = solde + montant_depot
            print(f"Dépôt réussi. Nouveau solde : {solde}€")
        else:
            print("Le montant doit être positif.")
            
    elif choix == "3":
        # Logique de retrait
        montant_retrait = float(input("Entrez le montant à retirer : "))
        if montant_retrait > solde:
            print("Action impossible : Solde insuffisant !")
        elif montant_retrait <= 0:
            print("Le montant doit être positif.")
        else:
            solde = solde - montant_retrait
            print(f"Retrait réussi. Nouveau solde : {solde}€")
            
    elif choix == "4":
        print("Merci d'avoir utilisé notre ATM. Au revoir !")
        continuer = False 
        
    else:
        print("Choix invalide ! Veuillez choisir une option entre 1 et 4.")


Exo 1
# 1. Initialisation
nb_personnes = int(input("Combien êtes-vous dans le groupe ? : "))
prix_base = float(input("Entrez le prix standard d'un billet : "))
liste_prix_payes = []

# 2. Boucle de traitement
for i in range(nb_personnes):
    print(f"\n--- Personne {i+1} ---")
    nom = input("Nom : ")
    age = int(input("Âge : "))
    
    # Calcul de la réduction selon les conditions
    if age < 18:
        prix_final = prix_base * 0.50  # 50% réduction
    elif 18 <= age <= 25:
        prix_final = prix_base * 0.70  # 30% réduction
    elif 26 <= age <= 64:
        prix_final = prix_base * 0.90  # 10% réduction
    else:
        prix_final = prix_base * 0.60  # 40% réduction
    
    # Ajout à la liste
    liste_prix_payes.append(prix_final)
    print(f"Prix pour {nom} : {prix_final}€")

# 3. Affichage final
total_groupe = sum(liste_prix_payes)
print("-" * 30)
print(f"Nombre de billets : {len(liste_prix_payes)}")
print(f"MONTANT TOTAL À PAYER : {total_groupe}€")


Exo 2
# 1. État initial
solde = 1000.0
continuer = True

# 2. Boucle principale (Menu)
while continuer:
    print("\n========= DISTRIBUTEUR (ATM) =========")
    print("1. Vérifier le solde")
    print("2. Dépôt")
    print("3. Retrait")
    print("4. Quitter")
    
    choix = input("Votre choix (1-4) : ")
    
    if choix == "1":
        print(f"Votre solde actuel est de : {solde}€")
        
    elif choix == "2":
        montant_depot = float(input("Montant à déposer : "))
        if montant_depot > 0:
            solde += montant_depot  # Équivalent à solde = solde + montant
            print(f"Dépôt effectué. Nouveau solde : {solde}€")
        else:
            print("Erreur : Le montant doit être positif.")
            
    elif choix == "3":
        montant_retrait = float(input("Montant à retirer : "))
        if montant_retrait > solde:
            print("ERREUR : Solde insuffisant pour ce retrait.")
        elif montant_retrait <= 0:
            print("Erreur : Le montant doit être positif.")
        else:
            solde -= montant_retrait
            print(f"Retrait effectué. Nouveau solde : {solde}€")
            
    elif choix == "4":
        print("Fin de session. Retirez votre carte. Au revoir !")
        continuer = False
        
    else:
        print("Option invalide, veuillez recommencer.")