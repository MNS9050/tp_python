import pygame
import random
import sys

# --- INITIALISATION ---
pygame.init()

# Dimensions
LARGEUR = 900
HAUTEUR = 600
ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Grand Prix Python - 5 Voitures")

# --- COULEURS ---
GRIS_ROUTE = (50, 50, 50)
BLANC = (255, 255, 255)
VERTE = (0, 255, 0)       # Toi
ROUGE = (255, 0, 0)
BLEU = (0, 0, 255)
JAUNE = (255, 255, 0)
VIOLET = (200, 0, 200)
NOIR = (0, 0, 0)

police = pygame.font.SysFont("Arial", 30)
police_victoire = pygame.font.SysFont("Arial", 60, bold=True)

# --- CONFIGURATION DE LA COURSE ---
LIGNE_ARRIVEE_X = 800
HAUTEUR_COULOIR = HAUTEUR // 5  # L'écran divisé en 5

# Liste des voitures. Chaque voiture est un Dictionnaire {clé: valeur}
# Cela permet de stocker plein d'infos sur chaque voiture
liste_voitures = [
    {"couleur": VERTE,  "y": 0 * HAUTEUR_COULOIR + 50, "x": 10, "vitesse": 0, "nom": "JOUEUR"},
    {"couleur": ROUGE,  "y": 1 * HAUTEUR_COULOIR + 50, "x": 10, "vitesse": 0, "nom": "Bot 1"},
    {"couleur": BLEU,   "y": 2 * HAUTEUR_COULOIR + 50, "x": 10, "vitesse": 0, "nom": "Bot 2"},
    {"couleur": JAUNE,  "y": 3 * HAUTEUR_COULOIR + 50, "x": 10, "vitesse": 0, "nom": "Bot 3"},
    {"couleur": VIOLET, "y": 4 * HAUTEUR_COULOIR + 50, "x": 10, "vitesse": 0, "nom": "Bot 4"}
]

course_terminee = False
gagnant = ""
horloge = pygame.time.Clock()

# --- FONCTION POUR DESSINER UNE VOITURE ---
def dessiner_f1(surface, x, y, couleur):
    # 1. Le corps de la F1
    pygame.draw.rect(surface, couleur, [x, y, 60, 30])
    # 2. Le nez pointu
    pygame.draw.polygon(surface, couleur, [(x+60, y), (x+60, y+30), (x+80, y+15)])
    # 3. Le cockpit (pilote)
    pygame.draw.circle(surface, NOIR, (x+40, y+15), 10)
    # 4. Les roues (Noires)
    pygame.draw.rect(surface, NOIR, [x+5, y-10, 20, 10])   # Roue Haut Gauche
    pygame.draw.rect(surface, NOIR, [x+45, y-10, 20, 10])  # Roue Haut Droite
    pygame.draw.rect(surface, NOIR, [x+5, y+30, 20, 10])   # Roue Bas Gauche
    pygame.draw.rect(surface, NOIR, [x+45, y+30, 20, 10])  # Roue Bas Droite

# --- BOUCLE DU JEU ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        # Redémarrer avec ESPACE
        if course_terminee and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                course_terminee = False
                gagnant = ""
                for v in liste_voitures:
                    v["x"] = 10
                    v["vitesse"] = 0

    if not course_terminee:
        # --- LOGIQUE ---
        
        # 1. Contrôle du JOUEUR (La voiture 0)
        touches = pygame.key.get_pressed()
        if touches[pygame.K_RIGHT]:
            liste_voitures[0]["vitesse"] += 0.2  # Accélération
        else:
            liste_voitures[0]["vitesse"] *= 0.98 # Ralentissement naturel (frottement)
        
        # 2. Intelligence Artificielle pour les autres voitures
        # On commence à 1 pour ne pas toucher à la voiture du joueur (0)
        for i in range(1, 5):
            voiture = liste_voitures[i]
            # Changement de vitesse aléatoire
            changement = random.uniform(-0.1, 0.3) 
            voiture["vitesse"] += changement
            
            # Limiter la vitesse max des bots pour laisser une chance au joueur
            if voiture["vitesse"] > 8:
                voiture["vitesse"] = 8

        # 3. Déplacement et Vérification Victoire
        for voiture in liste_voitures:
            voiture["x"] += voiture["vitesse"]
            
            # Si une voiture dépasse la ligne
            if voiture["x"] > LIGNE_ARRIVEE_X and not course_terminee:
                course_terminee = True
                gagnant = voiture["nom"]

    # --- DESSIN ---
    ecran.fill(GRIS_ROUTE)

    # Dessiner la ligne d'arrivée
    pygame.draw.rect(ecran, BLANC, [LIGNE_ARRIVEE_X, 0, 10, HAUTEUR])
    # Dessiner un damier sur la ligne d'arrivée (optionnel pour le style)
    for i in range(0, HAUTEUR, 20):
        if (i // 20) % 2 == 0:
            pygame.draw.rect(ecran, NOIR, [LIGNE_ARRIVEE_X, i, 10, 20])

    # Dessiner les lignes de séparation des couloirs
    for i in range(1, 5):
        pygame.draw.line(ecran, BLANC, (0, i * HAUTEUR_COULOIR), (LARGEUR, i * HAUTEUR_COULOIR), 3)

    # Dessiner les voitures
    for voiture in liste_voitures:
        dessiner_f1(ecran, voiture["x"], voiture["y"], voiture["couleur"])

    # Affichage du gagnant
    if course_terminee:
        # Créer un panneau semi-transparent
        s = pygame.Surface((600, 200))
        s.set_alpha(200)
        s.fill(NOIR)
        ecran.blit(s, (150, 200))
        
        texte = police_victoire.render(f"VAINQUEUR : {gagnant} !", True, BLANC)
        texte_info = police.render("Appuie sur ESPACE pour rejouer", True, JAUNE)
        
        ecran.blit(texte, (LARGEUR//2 - texte.get_width()//2, HAUTEUR//2 - 50))
        ecran.blit(texte_info, (LARGEUR//2 - texte_info.get_width()//2, HAUTEUR//2 + 20))

    pygame.display.flip()
    horloge.tick(60)