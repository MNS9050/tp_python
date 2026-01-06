##exo1
phrase = input("Entrer une phrase")
def conversionC(texte):
    return texte.capitalize()
def conversionM(texte):
    return texte.casefold()
def compteOc(texte, a):
    return texte.count(a)

def startW(texte, mot):
    return texte.startswith(mot)    
def endW(texte, mot):
    return texte.endswith(mot)

print("en capital la phrase est : ", conversionC(phrase))
print("cette phrase en minuscule donne : ",conversionM(phrase))
mot_compter = input("Quelle mot de la phrase voulez vous compter? : ")
res_compte = compteOc(phrase,mot_compter)
print(f"{mot_compter} apparait {res_compte} lettres")
mot_debut = input("Vérifier si la phrase commence par : ")
print("Résultat :", startW(phrase, mot_debut))

import datetime
import math
import time



#exo 2 
def exec_substituer(t, ancien, nouveau):
    return t.replace(ancien, nouveau)

def exec_diviser(t):
    return t.split()

def exec_combiner(liste):
    return ",".join(liste)

def exec_verifier_alphanum(t):
    return t.isalnum()

#exo 3
def formater_centre(t, largeur):
    return t.center(largeur)

def formater_gauche(t, largeur):
    return t.ljust(largeur)

def formater_droite(t, largeur):
    return t.rjust(largeur)

def remplir_zeros(t, largeur):
    return t.zfill(largeur)




# Exercice 1 
def obtenir_maintenant():
    return datetime.datetime.now()

def formater_date_fr(dt):
    return dt.strftime("%d/%m/%Y")

# Exercice 2 
def ajouter_semaine(dt):
    return dt + datetime.timedelta(days=7)

def difference_jours(date1, date2):
    delta = date1 - date2
    return abs(delta.days)

# Exercice 3 
def texte_vers_date(chaine, format_code):
    return datetime.datetime.strptime(chaine, format_code)

def heure_personnalisee():
    return datetime.datetime.now().strftime("Heure : %H:%M:%S")


# --- TRAVAUX PRATIQUES ---

# Exercice 1 
def addition(a, b):
    return a + b

# Exercice 2 
def calcul_volume(longueur, largeur, hauteur=10):
    return longueur * largeur * hauteur

# Exercice 3
def analyser_liste(nombres_str):
    nombres = [float(x) for x in nombres_str.split()]
    somme = sum(nombres)
    moyenne = somme / len(nombres)
    maximum = max(nombres)
    print(f"Somme : {somme}")
    print(f"Moyenne : {moyenne}")
    print(f"Maximum : {maximum}")

# Exercice 4
def arrondi(nombre, decimales=2):
    facteur = 10 ** decimales
    return math.ceil(nombre * facteur) / facteur

# Exercice 5 
def calcul_racine(n):
    if n >= 0:
        return math.sqrt(n)
    return "Erreur : nombre négatif"

# Exercice 6 
def compteur(seconds):
    for i in range(seconds, -1, -1):
        print(f"Temps restant : {i}s")
        time.sleep(1)
    print("Temps écoulé !")

# Exercice 7 
def convertir_angles(degres):
    return math.radians(degres)

# Exercice 8 
def decrire_personne(nom, age, profession="Étudiant"):
    print(f"Nom : {nom}, Âge : {age}, Profession : {profession}")

# Exercice 9 
def somme_serie(debut, fin, pas=1):
    return sum(range(debut, fin, pas))

# Exercice 10 
def chronometrer_operation():
    debut_chrono = time.time()
    somme_totale = 0
    for i in range(1, 1000001):
        somme_totale += i
    fin_chrono = time.time()
    print(f"Temps écoulé : {fin_chrono - debut_chrono} secondes")

# Bonus 
calcul_rapide = lambda x, y: x + y