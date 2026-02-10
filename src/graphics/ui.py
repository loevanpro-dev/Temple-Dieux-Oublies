"""
Module de rendu graphique - Interface utilisateur.

Ce module fournit les éléments d'interface utilisateur :
- Boutons stylisés
- Panneaux UI
- Bannières de salle
"""

import pygame
from src.constants import *
from src.graphics.core import GraphicsCore


class GraphicsUI:
    """Éléments d'interface utilisateur."""

    @staticmethod
    def draw_fancy_button(surface, rect, text, is_selected=False, is_active=True):
        """Dessine un bouton stylisé."""
        if not is_active:
            bg_color = DARK_GRAY
            border_color = GRAY
            text_color = LIGHT_GRAY
        elif is_selected:
            bg_color = DARK_BLUE
            border_color = LIGHT_BLUE
            text_color = WHITE
        else:
            bg_color = BLUE
            border_color = LIGHT_BLUE
            text_color = WHITE

        # Fond avec dégradé
        lighter_bg = tuple(min(255, c + 30) for c in bg_color)
        GraphicsCore.draw_gradient_rect(surface, rect, bg_color, lighter_bg, True)

        # Bordure double
        pygame.draw.rect(surface, border_color, rect, 3)
        inner_rect = pygame.Rect(rect.x + 5, rect.y + 5, rect.width - 10, rect.height - 10)
        pygame.draw.rect(surface, border_color, inner_rect, 1)

        # Texte avec ombre
        font = pygame.font.Font(None, 32)
        text_surface = font.render(text, True, text_color)
        text_rect = text_surface.get_rect(center=rect.center)

        # Ombre
        shadow_surface = font.render(text, True, BLACK)
        surface.blit(shadow_surface, (text_rect.x + 2, text_rect.y + 2))
        surface.blit(text_surface, text_rect)

    @staticmethod
    def draw_room_banner(surface, rect, room_name, theme):
        """Dessine un bandeau visuel pour afficher la salle actuelle avec son thème."""
        # Couleurs et symboles par thème
        theme_config = {
            "entrance": {"color": STONE_COLOR, "dark": DARK_STONE, "icon": "🏛️", "bg": DARK_GRAY},
            "greek": {"color": SKY_BLUE, "dark": DARK_BLUE, "icon": "⚡", "bg": BLUE},
            "egyptian": {"color": SAND_COLOR, "dark": DARK_SAND, "icon": "☥", "bg": DARK_BROWN},
            "nordic": {"color": LIGHT_ICE, "dark": DARK_ICE, "icon": "❄️", "bg": BLUE},
            "roman": {"color": ROMAN_PURPLE, "dark": DARK_ROMAN_PURPLE, "icon": "🏺", "bg": MARBLE_GRAY},
            "chinese": {"color": CHINESE_GOLD, "dark": DARK_CHINESE_RED, "icon": "🐉", "bg": CHINESE_RED},
            "maya": {"color": TURQUOISE, "dark": DARK_JUNGLE, "icon": "🌿", "bg": JUNGLE_GREEN}
        }

        config = theme_config.get(theme, theme_config["entrance"])

        # Fond avec dégradé thématique (plus transparent pour voir le personnage)
        panel_surface = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        panel_surface.fill((*config["bg"], 180))
        surface.blit(panel_surface, rect)

        # Dégradé subtil
        for i in range(rect.height):
            alpha = int(40 * (1 - i / rect.height))
            line_color = (*config["color"], alpha)
            pygame.draw.line(surface, line_color, (rect.x, rect.y + i), (rect.x + rect.width, rect.y + i))

        # Bordure thématique épaisse
        pygame.draw.rect(surface, config["color"], rect, 4)
        pygame.draw.rect(surface, config["dark"], pygame.Rect(rect.x + 4, rect.y + 4, rect.width - 8, rect.height - 8), 2)

        # Icône thématique (plus petite)
        font_icon = pygame.font.Font(None, 40)
        icon_surface = font_icon.render(config["icon"], True, config["color"])
        icon_x = rect.x + 12
        icon_y = rect.centery - icon_surface.get_height() // 2
        # Ombre de l'icône
        icon_shadow = font_icon.render(config["icon"], True, BLACK)
        surface.blit(icon_shadow, (icon_x + 2, icon_y + 2))
        surface.blit(icon_surface, (icon_x, icon_y))

        # Nom de la salle (plus petit)
        font_title = pygame.font.Font(None, 32)
        title_surface = font_title.render(room_name, True, WHITE)
        title_x = icon_x + icon_surface.get_width() + 15
        title_y = rect.centery - title_surface.get_height() // 2
        # Ombre du texte
        title_shadow = font_title.render(room_name, True, BLACK)
        surface.blit(title_shadow, (title_x + 2, title_y + 2))
        surface.blit(title_surface, (title_x, title_y))

    @staticmethod
    def draw_ui_panel(surface, rect, title="", content_lines=None):
        """Dessine un panneau UI décoratif."""
        # Fond semi-transparent
        panel_surface = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        panel_surface.fill((*BLACK, 200))
        surface.blit(panel_surface, rect)

        # Bordure dorée
        pygame.draw.rect(surface, GOLD, rect, 3)
        inner_rect = pygame.Rect(rect.x + 5, rect.y + 5, rect.width - 10, rect.height - 10)
        pygame.draw.rect(surface, DARK_GOLD, inner_rect, 1)

        # Titre
        if title:
            font_title = pygame.font.Font(None, 36)
            title_surface = font_title.render(title, True, GOLD)
            title_rect = title_surface.get_rect(center=(rect.centerx, rect.y + 25))
            surface.blit(title_surface, title_rect)

        # Contenu
        if content_lines:
            font_content = pygame.font.Font(None, 28)
            y_offset = rect.y + 60
            for line in content_lines:
                line_surface = font_content.render(line, True, WHITE)
                surface.blit(line_surface, (rect.x + 20, y_offset))
                y_offset += 35
