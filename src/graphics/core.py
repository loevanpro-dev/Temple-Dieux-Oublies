"""
Module de rendu graphique - Fonctions de base.

Ce module fournit les fonctions de base pour le rendu graphique :
- Dégradés de couleurs
- Textures (pierre, bois)
- Éléments de jeu (portes, objets, autels, joueur)
"""

import pygame
import math
from src.constants import *


class GraphicsCore:
    """Fonctions graphiques de base et éléments de jeu."""

    @staticmethod
    def draw_gradient_rect(surface, rect, color1, color2, vertical=True):
        """
        Dessine un rectangle avec dégradé de couleur progressif.

        Args:
            surface (pygame.Surface): Surface de dessin
            rect (pygame.Rect): Rectangle à remplir
            color1 (tuple): Couleur de départ (R,G,B)
            color2 (tuple): Couleur d'arrivée (R,G,B)
            vertical (bool): True pour dégradé vertical, False pour horizontal

        Example:
            draw_gradient_rect(screen, pygame.Rect(0,0,100,100), (0,0,0), (255,255,255))
        """
        if vertical:
            for y in range(rect.height):
                ratio = y / rect.height
                color = tuple(int(c1 + (c2 - c1) * ratio) for c1, c2 in zip(color1, color2))
                pygame.draw.line(surface, color,
                               (rect.x, rect.y + y),
                               (rect.x + rect.width, rect.y + y))
        else:
            for x in range(rect.width):
                ratio = x / rect.width
                color = tuple(int(c1 + (c2 - c1) * ratio) for c1, c2 in zip(color1, color2))
                pygame.draw.line(surface, color,
                               (rect.x + x, rect.y),
                               (rect.x + x, rect.y + rect.height))

    @staticmethod
    def draw_stone_texture(surface, rect):
        """Dessine une texture de pierre réaliste."""
        # Fond de base avec dégradé
        GraphicsCore.draw_gradient_rect(surface, rect, DARK_STONE, LIGHT_STONE, True)

        # Ajout de fissures aléatoires
        for i in range(3):
            x_start = rect.x + (rect.width * (i * 0.3))
            y_start = rect.y + (rect.height * 0.2)
            x_end = x_start + 15
            y_end = y_start + rect.height * 0.6
            pygame.draw.line(surface, DARK_GRAY, (x_start, y_start), (x_end, y_end), 1)

        # Bordure en relief
        pygame.draw.rect(surface, LIGHT_STONE, rect, 2)
        pygame.draw.line(surface, DARK_STONE, (rect.x, rect.y), (rect.x + rect.width, rect.y), 2)
        pygame.draw.line(surface, DARK_STONE, (rect.x, rect.y), (rect.x, rect.y + rect.height), 2)

    @staticmethod
    def draw_wood_texture(surface, rect):
        """Dessine une texture de bois."""
        GraphicsCore.draw_gradient_rect(surface, rect, DARK_BROWN, BROWN, False)

        # Lignes de bois
        for i in range(5):
            y = rect.y + (rect.height // 6) * i
            pygame.draw.line(surface, LIGHT_BROWN, (rect.x, y), (rect.x + rect.width, y), 1)

        pygame.draw.rect(surface, DARK_BROWN, rect, 3)

    @staticmethod
    def draw_ornate_door(surface, rect, locked=False):
        """Dessine une porte ornée."""
        color = DARK_RED if locked else DARK_GREEN
        light_color = RED if locked else GREEN

        # Corps de la porte
        GraphicsCore.draw_gradient_rect(surface, rect, color, light_color, True)

        # Ornements
        center_x = rect.x + rect.width // 2
        center_y = rect.y + rect.height // 2

        # Cercle central (poignée)
        pygame.draw.circle(surface, GOLD, (center_x, center_y), 8)
        pygame.draw.circle(surface, DARK_GOLD, (center_x, center_y), 8, 2)

        # Bordure décorative
        pygame.draw.rect(surface, GOLD, rect, 4)
        inner_rect = pygame.Rect(rect.x + 5, rect.y + 5, rect.width - 10, rect.height - 10)
        pygame.draw.rect(surface, DARK_GOLD, inner_rect, 2)

    @staticmethod
    def draw_glowing_item(surface, x, y, radius, color, pulse_time):
        """Dessine un objet avec effet de brillance pulsante."""
        pulse = abs(math.sin(pulse_time * 0.05)) * 0.3 + 0.7

        # Halo externe
        for i in range(3):
            alpha_color = tuple(min(255, int(c * pulse)) for c in color)
            glow_radius = int(radius * (1.5 + i * 0.3))
            glow_surface = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surface, (*alpha_color, 30), (glow_radius, glow_radius), glow_radius)
            surface.blit(glow_surface, (x - glow_radius, y - glow_radius))

        # Objet principal
        pygame.draw.circle(surface, color, (x, y), radius)
        pygame.draw.circle(surface, WHITE, (x - radius//3, y - radius//3), radius//4)
        pygame.draw.circle(surface, DARK_GOLD, (x, y), radius, 2)

    @staticmethod
    def draw_ornate_altar(surface, rect, theme="greek"):
        """Dessine un autel décoratif selon le thème."""
        if theme == "greek":
            base_color = LIGHT_BLUE
            accent_color = GOLD
            symbol = "Ω"
        elif theme == "egyptian":
            base_color = SAND_COLOR
            accent_color = GOLD
            symbol = "☥"
        elif theme == "nordic":
            base_color = LIGHT_ICE
            accent_color = LIGHT_BLUE
            symbol = "ᚦ"
        elif theme == "roman":
            base_color = MARBLE_WHITE
            accent_color = ROMAN_PURPLE
            symbol = "⚔"
        elif theme == "chinese":
            base_color = CHINESE_GOLD
            accent_color = CHINESE_RED
            symbol = "龍"
        elif theme == "maya":
            base_color = TURQUOISE
            accent_color = JUNGLE_GREEN
            symbol = "☼"
        else:
            base_color = LIGHT_BLUE
            accent_color = GOLD
            symbol = "⚡"

        # Base de l'autel
        base_rect = pygame.Rect(rect.x, rect.y + rect.height // 2, rect.width, rect.height // 2)
        GraphicsCore.draw_gradient_rect(surface, base_rect, DARK_STONE, base_color, True)

        # Dessus de l'autel
        top_rect = pygame.Rect(rect.x - 10, rect.y + rect.height // 2 - 10, rect.width + 20, 20)
        pygame.draw.rect(surface, STONE_COLOR, top_rect)
        pygame.draw.rect(surface, BLACK, top_rect, 2)

        # Partie supérieure
        top_part = pygame.Rect(rect.x + 20, rect.y, rect.width - 40, rect.height // 2 - 10)
        GraphicsCore.draw_gradient_rect(surface, top_part, base_color, WHITE, True)

        # Symbole au centre
        font = pygame.font.Font(None, 60)
        symbol_text = font.render(symbol, True, accent_color)
        symbol_rect = symbol_text.get_rect(center=(rect.x + rect.width // 2, rect.y + rect.height // 3))

        # Ombre du symbole
        shadow_text = font.render(symbol, True, BLACK)
        surface.blit(shadow_text, (symbol_rect.x + 2, symbol_rect.y + 2))
        surface.blit(symbol_text, symbol_rect)

        # Bordure dorée
        pygame.draw.rect(surface, GOLD, rect, 3)

    @staticmethod
    def draw_player_with_shadow(surface, x, y, width, height, direction):
        """Dessine le joueur avec ombre et détails."""
        # Ombre
        shadow_rect = pygame.Rect(x + 5, y + height - 5, width, 10)
        shadow_surface = pygame.Surface((width, 10), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow_surface, (0, 0, 0, 80), (0, 0, width, 10))
        surface.blit(shadow_surface, shadow_rect)

        # Corps du personnage (archéologue)
        body_color = BROWN
        GraphicsCore.draw_gradient_rect(surface, pygame.Rect(x, y, width, height), body_color, LIGHT_BROWN, True)

        # Chapeau d'explorateur
        hat_rect = pygame.Rect(x + 5, y - 8, width - 10, 8)
        pygame.draw.rect(surface, DARK_BROWN, hat_rect)
        hat_brim = pygame.Rect(x, y - 5, width, 5)
        pygame.draw.rect(surface, BROWN, hat_brim)

        # Sac à dos
        backpack_rect = pygame.Rect(x + width - 12, y + 5, 10, 15)
        pygame.draw.rect(surface, DARK_GREEN, backpack_rect)
        pygame.draw.rect(surface, BLACK, backpack_rect, 1)

        # Yeux selon la direction
        eye_color = WHITE
        pupil_color = BLACK

        if direction == "down":
            left_eye = (x + 12, y + 20)
            right_eye = (x + 28, y + 20)
        elif direction == "up":
            left_eye = (x + 12, y + 10)
            right_eye = (x + 28, y + 10)
        elif direction == "left":
            left_eye = (x + 8, y + 15)
            right_eye = (x + 8, y + 25)
        else:  # right
            left_eye = (x + 32, y + 15)
            right_eye = (x + 32, y + 25)

        pygame.draw.circle(surface, eye_color, left_eye, 4)
        pygame.draw.circle(surface, pupil_color, left_eye, 2)
        pygame.draw.circle(surface, eye_color, right_eye, 4)
        pygame.draw.circle(surface, pupil_color, right_eye, 2)

        # Bordure
        pygame.draw.rect(surface, BLACK, (x, y, width, height), 2)
