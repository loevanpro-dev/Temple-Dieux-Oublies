"""
Constantes et configuration du jeu.

Ce module centralise toutes les constantes utilisées dans le jeu :
- Dimensions de l'écran et FPS
- Palette de couleurs thématiques (or, pierre, sable, glace)
- Paramètres du joueur (taille, vitesse)
- Paramètres des murs et distances d'interaction

Note:
    Les dimensions d'écran sont adaptées dynamiquement au
    bureau de l'utilisateur pour un vrai plein écran.
"""

import pygame

def _detect_desktop_resolution(default_w: int = 1920, default_h: int = 1080) -> tuple[int, int]:
    """Détecte la résolution du bureau pour le plein écran.

    Tente d'initialiser le module d'affichage de pygame pour récupérer
    la résolution courante. En cas d'échec, retourne une valeur par défaut.
    """
    try:
        if not pygame.display.get_init():
            pygame.display.init()
        info = pygame.display.Info()
        w = getattr(info, "current_w", None) or default_w
        h = getattr(info, "current_h", None) or default_h
        # Sécurité: valeurs plausibles
        if w < 640 or h < 480:
            return default_w, default_h
        return int(w), int(h)
    except Exception:
        return default_w, default_h

# =============================================================================
# PARAMÈTRES DE L'ÉCRAN ET PERFORMANCE
# =============================================================================

FULLSCREEN = True     # Mode plein écran activé

# Résolution dynamique du bureau pour éviter les bandes noires
_W, _H = _detect_desktop_resolution()
SCREEN_WIDTH = _W     # Largeur de l'écran en pixels
SCREEN_HEIGHT = _H    # Hauteur de l'écran en pixels
FPS = 60              # Images par seconde (fluidité du jeu)

# =============================================================================
# COULEURS DE BASE
# =============================================================================

WHITE = (255, 255, 255)        # Blanc pur
BLACK = (0, 0, 0)              # Noir pur
GRAY = (128, 128, 128)         # Gris moyen
DARK_GRAY = (64, 64, 64)       # Gris foncé
LIGHT_GRAY = (200, 200, 200)   # Gris clair

# =============================================================================
# COULEURS THÉMATIQUES - OR ET MÉTAUX
# =============================================================================

GOLD = (255, 215, 0)           # Or brillant (artefacts, UI)
DARK_GOLD = (184, 134, 11)     # Or foncé (ombres)
BRONZE = (205, 127, 50)        # Bronze antique

# Brun et terre (personnage, bois)
BROWN = (139, 69, 19)              # Brun moyen
DARK_BROWN = (101, 67, 33)         # Brun foncé
LIGHT_BROWN = (181, 101, 29)       # Brun clair

# =============================================================================
# THÈME GREC - BLEUS OLYMPIENS
# =============================================================================

BLUE = (0, 120, 215)               # Bleu principal
DARK_BLUE = (0, 60, 120)           # Bleu nuit profond
LIGHT_BLUE = (135, 206, 250)       # Bleu ciel clair
SKY_BLUE = (100, 149, 237)         # Bleu ciel de l'Olympe

# =============================================================================
# COULEURS FONCTIONNELLES
# =============================================================================

GREEN = (0, 200, 0)                # Vert (portes ouvertes)
DARK_GREEN = (0, 100, 0)           # Vert foncé
FOREST_GREEN = (34, 139, 34)       # Vert forêt

RED = (200, 0, 0)                  # Rouge (portes verrouillées)
DARK_RED = (139, 0, 0)             # Rouge foncé

# =============================================================================
# THÈME ÉGYPTIEN - SABLE ET PIERRE
# =============================================================================

STONE_COLOR = (169, 169, 169)      # Pierre grise (murs)
DARK_STONE = (105, 105, 105)       # Pierre sombre
LIGHT_STONE = (192, 192, 192)      # Pierre claire

SAND_COLOR = (238, 214, 175)       # Sable du désert
DARK_SAND = (194, 178, 128)        # Sable foncé
LIGHT_SAND = (255, 239, 213)       # Sable clair

# =============================================================================
# THÈME NORDIQUE - GLACE ET NEIGE
# =============================================================================

ICE_COLOR = (176, 224, 230)        # Glace cyan
DARK_ICE = (112, 128, 144)         # Glace sombre
LIGHT_ICE = (224, 255, 255)        # Glace brillante

# Couleurs diverses
PURPLE = (147, 112, 219)           # Pourpre
ORANGE = (255, 140, 0)             # Orange (flammes)

# =============================================================================
# THÈME ROMAIN - POURPRE ET MARBRE
# =============================================================================

ROMAN_PURPLE = (128, 0, 128)       # Pourpre impérial romain
DARK_ROMAN_PURPLE = (80, 0, 80)    # Pourpre foncé
MARBLE_WHITE = (250, 250, 250)     # Marbre blanc
MARBLE_GRAY = (220, 220, 220)      # Marbre gris

# =============================================================================
# THÈME CHINOIS - ROUGE ET OR
# =============================================================================

CHINESE_RED = (227, 6, 19)         # Rouge chinois traditionnel
DARK_CHINESE_RED = (139, 0, 0)     # Rouge foncé
CHINESE_GOLD = (255, 223, 0)       # Or chinois
JADE_GREEN = (0, 168, 107)         # Vert jade

# =============================================================================
# THÈME MAYA - VERT JUNGLE ET PIERRE
# =============================================================================

JUNGLE_GREEN = (34, 139, 34)       # Vert jungle maya
DARK_JUNGLE = (0, 100, 0)          # Jungle sombre
MAYA_STONE = (139, 137, 137)       # Pierre maya grise
TURQUOISE = (64, 224, 208)         # Turquoise maya

# =============================================================================
# PARAMÈTRES DU JOUEUR
# =============================================================================

PLAYER_SIZE = 40                   # Taille du sprite du joueur (pixels)
PLAYER_SPEED = 5                   # Vitesse de déplacement (pixels/frame)
INTERACTION_DISTANCE = 150         # Distance max pour interagir (pixels)

# =============================================================================
# PARAMÈTRES DE L'ENVIRONNEMENT
# =============================================================================

WALL_THICKNESS = 50                # Épaisseur des murs extérieurs
WALL_BORDER_THICKNESS = 3          # Épaisseur des bordures de murs
