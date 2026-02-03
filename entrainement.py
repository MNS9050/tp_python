a = int(input("Entrer le nombre d'employiers : "))
malist = []
for i in range(a):
    pr = input(f"Entrer le nom de l'employer {i+1} : ")
    nom = input(f"Entrer le nom de l'employer {i+1} : ")
    sal = int(input(f"Entrer salaire de l'emp {i+1} : "))
    anc = int(input(f"Mettre l'ancienneter"))
    if anc < 2 :
        prime = (sal * 0)/100
        print("aucune prime")
        nvsal = sal + prime
    elif anc >= 2 and anc <=5 :
        prime = (sal * 5)/100
        nvsal = sal + prime
    elif anc >= 5 and anc <=10 :
         prime = (sal * 10)/100
         nvsal = sal + prime
    else :
         prime = (sal * 15)/100
         nvsal = sal + prime

    malist.append(nvsal)
    print(f"L'employé {pr} {nom} (Ancienneté: {anc} ans) aura un salaire final de : {nvsal}€")

print(malist)



#exo 2
# Configuration
mot_de_passe_correct = False
tentatives_restantes = 3

print("Veuillez créer un mot de passe robuste.")
print("Critères : 8 caractères minimum, 1 majuscule, 1 chiffre.")

while tentatives_restantes > 0 and not mot_de_passe_correct:
    mdp = input(f"\nSaisissez votre mot de passe ({tentatives_restantes} tentatives restantes) : ")
    
    # Vérification des critères
    longueur_ok = len(mdp) >= 8
    a_majuscule = False
    a_chiffre = False
    
    # On parcourt chaque caractère du mot de passe pour vérifier les types
    for caractere in mdp:
        if caractere.isupper():
            a_majuscule = True
        if caractere.isdigit():
            a_chiffre = True
            
    # Validation globale
    if longueur_ok and a_majuscule and a_chiffre:
        print("Félicitations ! Mot de passe valide et accepté.")
        mot_de_passe_correct = True
    else:
        tentatives_restantes -= 1
        print("Erreur : Le mot de passe ne respecte pas les critères.")
        
        # Aide l'utilisateur à comprendre pourquoi ça a échoué
        if not longueur_ok: print("- Au moins 8 caractères requis.")
        if not a_majuscule: print("- Au moins une majuscule requise.")
        if not a_chiffre: print("- Au moins un chiffre requis.")

# Sortie de boucle
if not mot_de_passe_correct:
    print("\nAccès bloqué. Vous avez épuisé vos 3 tentatives.")


#exo 4
print("Bienvenue a la banque")

# 1. On initialise le solde AVANT la boucle
solde = 0
choix = ""

# 2. On utilise 'while' pour que le menu tourne jusqu'à ce qu'on tape "Quitter"
while choix != "Quitter":
    print("\n--- MENU ---")
    print("Verifie le solde | Depot | Retrait | Quitter")
    
    choix = input("Saisissez un choix : ")

    if choix == "Depot":
        montant = float(input("Entrez le montant a deposer : "))
        solde += montant
        print(f"Vous avez déposé {montant}. Solde actuel : {solde}")
    
    elif choix == "Retrait":
        montant = float(input("Entrez le montant a retirer : "))
        # On vérifie si on a assez d'argent (ce bloc est bien décalé vers la droite)
        if montant > solde:
            print("Fonds insuffisants pour ce retrait.")
        else:
            solde -= montant
            print(f"Vous avez retiré {montant}. Solde actuel : {solde}")
            
    elif choix == "Verifie le solde":
        print(f"Votre solde actuel est : {solde}")
        
    elif choix == "Quitter":
        print("Merci d'avoir utilisé notre service bancaire. Au revoir!")
    
    else:
        print("Choix non reconnu, merci de respecter l'orthographe (ex: Depot).")