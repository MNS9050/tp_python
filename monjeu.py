import pygame
import random
import sys

# --- INITIALISATION ---
pygame.init()

# Dimensions de l'écran
LARGEUR = 800
HAUTEUR = 600
ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Space Dodger - Version Avions")

# --- COULEURS & POLICE ---
BLANC = (255, 255, 255)
NOIR = (10, 10, 30)
ROUGE_FONCE = (200, 50, 50)
BLEU_CLAIR = (100, 200, 255)
JAUNE = (255, 215, 0)

police = pygame.font.SysFont("Arial", 30)
police_game_over = pygame.font.SysFont("Arial", 60, bold=True)

# --- PARAMÈTRES ---
joueur_taille = 60 # Un peu plus grand pour l'avion
joueur_x = LARGEUR / 2 - joueur_taille / 2
joueur_y = HAUTEUR - joueur_taille - 10
joueur_vitesse = 8

ennemis = []
taille_ennemi = 50
vitesse_ennemi_base = 5
frequence_apparition = 25
compteur_apparition = 0

score = 0
jeu_actif = True
horloge = pygame.time.Clock()

# ==========================================
# --- NOUVEAU : CRÉATION DES IMAGES ---
# ==========================================

# Fonction pour créer une forme d'avion (triangle)
def creer_image_avion(taille, couleur, direction="haut"):
    # Créer une surface transparente
    image = pygame.Surface((taille, taille), pygame.SRCALPHA)
    
    if direction == "haut":
        # Points du triangle (nez en haut, ailes en bas)
        points = [(taille // 2, 0), (0, taille), (taille, taille)]
    else:
        # Points du triangle (nez en bas, ailes en haut)
        points = [(0, 0), (taille, 0), (taille // 2, taille)]
        
    pygame.draw.polygon(image, couleur, points)
    return image

# On génère les images UNE SEULE FOIS au début
img_joueur = creer_image_avion(joueur_taille, BLEU_CLAIR, "haut")
img_ennemi = creer_image_avion(taille_ennemi, ROUGE_FONCE, "bas")

# ==========================================


# --- BOUCLE PRINCIPALE ---
while True:
    # 1. Gestion des événements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if not jeu_actif and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                ennemis = []
                joueur_x = LARGEUR / 2 - joueur_taille / 2
                score = 0
                vitesse_ennemi_base = 5
                jeu_actif = True

    if jeu_actif:
        # 2. Déplacement
        touches = pygame.key.get_pressed()
        if touches[pygame.K_LEFT] and joueur_x > 0:
            joueur_x -= joueur_vitesse
        if touches[pygame.K_RIGHT] and joueur_x < LARGEUR - joueur_taille:
            joueur_x += joueur_vitesse

        # 3. Gestion des Ennemis
        compteur_apparition += 1
        if compteur_apparition >= frequence_apparition:
            x_alea = random.randint(0, LARGEUR - taille_ennemi)
            # On garde des Rectangles invisibles pour gérer les positions et collisions
            ennemis.append(pygame.Rect(x_alea, -taille_ennemi, taille_ennemi, taille_ennemi))
            compteur_apparition = 0

        for ennemi in ennemis:
            ennemi.y += vitesse_ennemi_base
        
        for ennemi in ennemis[:]:
            if ennemi.y > HAUTEUR:
                ennemis.remove(ennemi)
                score += 1
                if score % 10 == 0:
                    vitesse_ennemi_base += 0.5

        # 4. Collisions (Le rectangle invisible du joueur rencontre un ennemi)
        joueur_rect = pygame.Rect(joueur_x, joueur_y, joueur_taille, joueur_taille)
        for ennemi in ennemis:
            if joueur_rect.colliderect(ennemi):
                jeu_actif = False

    # --- DESSIN ---
    ecran.fill(NOIR)

    if jeu_actif:
        # --- NOUVEAU : On dessine les IMAGES au lieu des rectangles ---
        
        # Dessiner l'image du joueur à sa position x, y
        ecran.blit(img_joueur, (joueur_x, joueur_y))
        
        # Dessiner l'image ennemie pour chaque ennemi de la liste
        for ennemi_rect in ennemis:
            # On utilise les coordonnées du rectangle invisible
            ecran.blit(img_ennemi, (ennemi_rect.x, ennemi_rect.y))
        
        texte_score = police.render(f"Score: {score}", True, BLANC)
        ecran.blit(texte_score, (10, 10))

    else:
        # Écran de Game Over (inchangé)
        texte_fin = police_game_over.render("CRASH !", True, ROUGE_FONCE)
        texte_score_final = police.render(f"Score Final : {score}", True, BLANC)
        texte_rejouer = police.render("Appuie sur ESPACE pour rejouer", True, JAUNE)
        ecran.blit(texte_fin, (LARGEUR//2 - texte_fin.get_width()//2, HAUTEUR//3))
        ecran.blit(texte_score_final, (LARGEUR//2 - texte_score_final.get_width()//2, HAUTEUR//2))
        ecran.blit(texte_rejouer, (LARGEUR//2 - texte_rejouer.get_width()//2, HAUTEUR//2 + 60))

    pygame.display.flip()
    horloge.tick(60)