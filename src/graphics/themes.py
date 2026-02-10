"""
Module de rendu graphique - Fonds thématiques.

Ce module fournit les fonds thématiques pour chaque civilisation :
- Entrance (Hall principal)
- Greek (Mythologie grecque)
- Egyptian (Égypte antique)
- Nordic (Mythologie nordique)
- Roman (Empire romain)
- Chinese (Chine impériale)
- Maya (Civilisation maya)
"""

import pygame
from src.constants import *
from src.graphics.core import GraphicsCore


class GraphicsThemes:
    """Fonds thématiques par civilisation."""

    @staticmethod
    def draw_themed_background(surface, theme, rect=None):
        """Dessine un fond thématique pour une salle."""
        if rect is None:
            rect = surface.get_rect()

        # Dispatcher vers la méthode spécifique
        theme_methods = {
            "entrance": GraphicsThemes._draw_entrance,
            "greek": GraphicsThemes._draw_greek,
            "egyptian": GraphicsThemes._draw_egyptian,
            "nordic": GraphicsThemes._draw_nordic,
            "roman": GraphicsThemes._draw_roman,
            "chinese": GraphicsThemes._draw_chinese,
            "maya": GraphicsThemes._draw_maya
        }

        method = theme_methods.get(theme, GraphicsThemes._draw_entrance)
        method(surface, rect)

    @staticmethod
    def _draw_entrance(surface, rect):
        """Dessine le fond du hall d'entrée."""
        # Fond gris pierre sans grille
        GraphicsCore.draw_gradient_rect(surface, rect, DARK_GRAY, GRAY, True)

        # Effet de dalles subtil (lignes fines espacées)
        for i in range(0, rect.height, 120):
            pygame.draw.line(surface, (*STONE_COLOR, 30), (0, i), (rect.width, i), 1)
        for i in range(0, rect.width, 120):
            pygame.draw.line(surface, (*STONE_COLOR, 30), (i, 0), (i, rect.height), 1)

    @staticmethod
    def _draw_greek(surface, rect):
        """Dessine le fond grec (colonnes olympiennes)."""
        # Fond bleu ciel dégradé
        GraphicsCore.draw_gradient_rect(surface, rect, DARK_BLUE, SKY_BLUE, True)

        # Dimensions proportionnelles
        top_margin = int(rect.height * 0.08)
        bottom_margin = int(rect.height * 0.12)
        col_width = max(40, int(rect.width * 0.03))
        col_height = rect.height - (top_margin + bottom_margin)
        capital_h = max(30, int(rect.height * 0.04))
        base_h = capital_h
        side_padding = int(rect.width * 0.05)

        # Colonnes espacées uniformément
        col_count = max(4, int(rect.width / 450))
        spacing = (rect.width - 2 * side_padding)
        for i in range(col_count):
            x = int(side_padding + i * (spacing / (col_count - 1)) - col_width // 2)
            # Colonne
            col_rect = pygame.Rect(x, top_margin + capital_h, col_width, col_height - capital_h - base_h)
            GraphicsCore.draw_gradient_rect(surface, col_rect, WHITE, LIGHT_STONE, False)

            # Cannelures (lignes verticales)
            for offset in range(int(col_width * 0.15), int(col_width * 0.85), max(6, int(col_width * 0.13))):
                pygame.draw.line(surface, STONE_COLOR,
                                 (x + offset, top_margin + capital_h + 20),
                                 (x + offset, rect.height - bottom_margin - base_h - 20), 2)

            # Chapiteau (haut)
            capital = pygame.Rect(x - int(col_width * 0.15), top_margin,
                                   col_width + int(col_width * 0.3), capital_h)
            GraphicsCore.draw_gradient_rect(surface, capital, GOLD, DARK_GOLD, True)
            pygame.draw.rect(surface, BLACK, capital, 2)

            # Base
            base = pygame.Rect(x - int(col_width * 0.15), rect.height - bottom_margin - base_h,
                               col_width + int(col_width * 0.3), base_h)
            GraphicsCore.draw_gradient_rect(surface, base, GOLD, DARK_GOLD, True)
            pygame.draw.rect(surface, BLACK, base, 2)

        # Frise décorative en haut (dimensionnée)
        step = max(60, int(rect.width * 0.04))
        tri_h = max(25, int(rect.height * 0.04))
        y_frieze = max(10, int(rect.height * 0.02))
        for x in range(0, rect.width, step):
            pygame.draw.polygon(surface, GOLD, [
                (x + int(step * 0.12), y_frieze),
                (x + int(step * 0.5), y_frieze),
                (x + int(step * 0.31), y_frieze + tri_h)
            ])
            pygame.draw.polygon(surface, DARK_GOLD, [
                (x + int(step * 0.12), y_frieze),
                (x + int(step * 0.5), y_frieze),
                (x + int(step * 0.31), y_frieze + tri_h)
            ], 2)

    @staticmethod
    def _draw_egyptian(surface, rect):
        """Dessine le fond égyptien (pyramide et hiéroglyphes)."""
        # Fond sable dégradé (désert au crépuscule)
        GraphicsCore.draw_gradient_rect(surface, rect, DARK_SAND, LIGHT_SAND, True)

        # Murs de pyramide en perspective (gauche et droite)
        wall_offset_x = int(rect.width * 0.10)
        wall_offset_y = int(rect.height * 0.14)

        # Mur gauche
        left_wall = [
            (0, 0), (wall_offset_x, wall_offset_y), (wall_offset_x, rect.height - wall_offset_y), (0, rect.height)
        ]
        pygame.draw.polygon(surface, DARK_BROWN, left_wall)
        pygame.draw.polygon(surface, BLACK, left_wall, 3)

        # Mur droit
        right_wall = [
            (rect.width, 0), (rect.width - wall_offset_x, wall_offset_y),
            (rect.width - wall_offset_x, rect.height - wall_offset_y), (rect.width, rect.height)
        ]
        pygame.draw.polygon(surface, DARK_BROWN, right_wall)
        pygame.draw.polygon(surface, BLACK, right_wall, 3)

        # Hiéroglyphes GÉANTS sur les murs
        font_large = pygame.font.Font(None, max(100, int(rect.height * 0.11)))
        symbols = ["☥", "𓂀", "𓁹", "𓆣", "𓃀", "𓆼"]

        # Mur gauche
        for i, symbol in enumerate(symbols[:3]):
            y = int(rect.height * 0.18) + i * int(rect.height * 0.20)
            text = font_large.render(symbol, True, GOLD)
            text_shadow = font_large.render(symbol, True, BLACK)
            surface.blit(text_shadow, (int(wall_offset_x * 0.26) + 2, y + 2))
            surface.blit(text, (int(wall_offset_x * 0.25), y))

        # Mur droit
        for i, symbol in enumerate(symbols[3:]):
            y = int(rect.height * 0.18) + i * int(rect.height * 0.20)
            text = font_large.render(symbol, True, GOLD)
            text_shadow = font_large.render(symbol, True, BLACK)
            x_txt = rect.width - int(wall_offset_x * 0.75)
            surface.blit(text_shadow, (x_txt - 2, y + 2))
            surface.blit(text, (x_txt, y))

        # Torches murales
        torch_xs = [int(rect.width * 0.07), rect.width - int(rect.width * 0.07)]
        torch_ys = [int(rect.height * v) for v in (0.14, 0.37, 0.60)]
        for x in torch_xs:
            for y in torch_ys:
                # Support de torche
                pygame.draw.rect(surface, DARK_BROWN, (x - 5, y - int(rect.height * 0.028), 10, int(rect.height * 0.055)))
                # Flamme
                flame_color = ORANGE if (y // 50) % 2 == 0 else GOLD
                pygame.draw.polygon(surface, flame_color, [
                    (x, y - int(rect.height * 0.03)), (x - int(rect.width * 0.01), y - int(rect.height * 0.009)), (x + int(rect.width * 0.01), y - int(rect.height * 0.009))
                ])
                pygame.draw.polygon(surface, GOLD, [
                    (x, y - int(rect.height * 0.024)), (x - int(rect.width * 0.007), y - int(rect.height * 0.014)), (x + int(rect.width * 0.007), y - int(rect.height * 0.014))
                ])

    @staticmethod
    def _draw_nordic(surface, rect):
        """Dessine le fond nordique (glace et runes)."""
        # Fond glacé avec dégradé froid
        GraphicsCore.draw_gradient_rect(surface, rect, DARK_ICE, LIGHT_ICE, True)

        # Stalactites de glace en haut
        stal_step = max(80, int(rect.width * 0.06))
        for x in range(int(rect.width * 0.03), rect.width, stal_step):
            height = max(30, int(rect.height * 0.04)) + (x % max(50, int(rect.width * 0.03)))
            pygame.draw.polygon(surface, WHITE, [
                (x, 0), (x - 15, 0), (x, height)
            ])
            pygame.draw.polygon(surface, LIGHT_ICE, [
                (x, 0), (x + 15, 0), (x, height)
            ])
            pygame.draw.polygon(surface, DARK_ICE, [
                (x, 0), (x - 15, 0), (x, height)
            ], 2)

        # Piliers de glace / troncs d'Yggdrasil stylisés
        side_padding = int(rect.width * 0.06)
        col_count = max(4, int(rect.width / 480))
        spacing = (rect.width - 2 * side_padding)
        col_width = max(40, int(rect.width * 0.028))
        top_margin = int(rect.height * 0.11)
        pillar_h = rect.height - 2 * top_margin
        for i in range(col_count):
            x = int(side_padding + i * (spacing / (col_count - 1)))
            pillar_rect = pygame.Rect(x, top_margin, col_width, pillar_h)
            GraphicsCore.draw_gradient_rect(surface, pillar_rect, LIGHT_ICE, WHITE, False)

            # Effet de cristaux
            for y_offset in range(0, pillar_rect.height, max(70, int(rect.height * 0.07))):
                y = pillar_rect.y + y_offset
                pygame.draw.line(surface, BLUE, (x + int(col_width * 0.2), y), (x + int(col_width * 0.8), y + int(col_width * 0.4)), 2)
                pygame.draw.line(surface, LIGHT_BLUE, (x + int(col_width * 0.3), y + int(col_width * 0.2)), (x + int(col_width * 0.7), y + int(col_width * 0.6)), 2)

            pygame.draw.rect(surface, BLUE, pillar_rect, 3)

        # Runes GÉANTES gravées dans la glace
        font_huge = pygame.font.Font(None, max(130, int(rect.height * 0.14)))
        runes = ["ᚠ", "ᚢ", "ᚦ", "ᚨ", "ᚱ", "ᛏ", "ᛁ", "ᛋ"]

        for i, rune in enumerate(runes[:4]):
            x = int(rect.width * 0.15) + i * int(rect.width * 0.18)
            y = int(rect.height * 0.23)
            # Gravure (effet 3D)
            text_shadow = font_huge.render(rune, True, DARK_ICE)
            text = font_huge.render(rune, True, LIGHT_BLUE)
            surface.blit(text_shadow, (x + 3, y + 3))
            surface.blit(text, (x, y))

        for i, rune in enumerate(runes[4:]):
            x = int(rect.width * 0.15) + i * int(rect.width * 0.18)
            y = int(rect.height * 0.48)
            text_shadow = font_huge.render(rune, True, DARK_ICE)
            text = font_huge.render(rune, True, LIGHT_BLUE)
            surface.blit(text_shadow, (x + 3, y + 3))
            surface.blit(text, (x, y))

        # Effet de neige qui tombe (particules statiques)
        for i in range(50):
            x = (i * 37) % rect.width
            y = (i * 67) % rect.height
            pygame.draw.circle(surface, WHITE, (x, y), 2)

    @staticmethod
    def _draw_roman(surface, rect):
        """Dessine le fond romain (marbre et colonnes)."""
        # Fond marbre blanc/gris avec dégradé
        GraphicsCore.draw_gradient_rect(surface, rect, MARBLE_GRAY, MARBLE_WHITE, True)

        # Motif de carreaux de marbre
        tile_size = max(80, int(rect.width * 0.05))
        for y in range(0, rect.height, tile_size):
            for x in range(0, rect.width, tile_size):
                if (x // tile_size + y // tile_size) % 2 == 0:
                    tile_rect = pygame.Rect(x, y, tile_size, tile_size)
                    pygame.draw.rect(surface, LIGHT_GRAY, tile_rect, 1)

        # Colonnes romaines massives avec chapiteaux corinthiens
        side_padding = int(rect.width * 0.06)
        col_count = max(5, int(rect.width / 380))
        spacing = (rect.width - 2 * side_padding)
        col_width = max(60, int(rect.width * 0.036))
        top_margin = int(rect.height * 0.07)
        body_h = rect.height - 2 * int(rect.height * 0.09)
        for i in range(col_count):
            x = int(side_padding + i * (spacing / (col_count - 1)))
            # Corps de la colonne
            col_rect = pygame.Rect(x, top_margin + 20, col_width, body_h)
            GraphicsCore.draw_gradient_rect(surface, col_rect, MARBLE_WHITE, LIGHT_STONE, False)

            # Cannelures verticales
            for offset in range(int(col_width * 0.14), int(col_width * 0.9), max(8, int(col_width * 0.18))):
                pygame.draw.line(surface, STONE_COLOR, (x + offset, top_margin + 40), (x + offset, rect.height - top_margin - 40), 2)

            # Chapiteau corinthien (pourpre impérial)
            capital = pygame.Rect(x - int(col_width * 0.22), top_margin - 20, int(col_width * 1.5), int(rect.height * 0.055))
            GraphicsCore.draw_gradient_rect(surface, capital, ROMAN_PURPLE, DARK_ROMAN_PURPLE, True)
            pygame.draw.rect(surface, GOLD, capital, 3)

            # Décoration dorée sur le chapiteau
            deco_h = max(30, int(rect.height * 0.04))
            for dy in range(0, deco_h, max(8, int(deco_h / 4))):
                pygame.draw.line(surface, GOLD, (capital.x + 5, capital.y + 10 + dy), (capital.x + capital.width - 5, capital.y + 10 + dy), 1)

            # Base carrée
            base = pygame.Rect(x - int(col_width * 0.22), rect.height - top_margin - int(rect.height * 0.06), int(col_width * 1.5), int(rect.height * 0.06))
            GraphicsCore.draw_gradient_rect(surface, base, ROMAN_PURPLE, DARK_ROMAN_PURPLE, True)
            pygame.draw.rect(surface, GOLD, base, 3)

        # Lettres romaines SPQR stylisées
        font_roman = pygame.font.Font(None, max(160, int(rect.height * 0.17)))
        letters = "SPQR"
        x_start = rect.width // 2 - int(rect.width * 0.12)
        for i, letter in enumerate(letters):
            x = x_start + i * int(rect.width * 0.07)
            y = rect.height // 2 - int(rect.height * 0.06)
            # Ombre
            text_shadow = font_roman.render(letter, True, DARK_ROMAN_PURPLE)
            surface.blit(text_shadow, (x + 4, y + 4))
            # Lettre principale
            text = font_roman.render(letter, True, ROMAN_PURPLE)
            surface.blit(text, (x, y))

    @staticmethod
    def _draw_chinese(surface, rect):
        """Dessine le fond chinois (rouge et or, dragons)."""
        # Fond rouge chinois dégradé
        GraphicsCore.draw_gradient_rect(surface, rect, DARK_CHINESE_RED, CHINESE_RED, True)

        # Motif de nuages stylisés (or)
        cloud_step_x = max(120, int(rect.width * 0.08))
        cloud_step_y = max(160, int(rect.height * 0.12))
        for x in range(0, rect.width, cloud_step_x):
            for y in range(0, rect.height, cloud_step_y):
                # Nuages chinois stylisés
                pygame.draw.circle(surface, (*CHINESE_GOLD, 50), (x, y), max(24, int(rect.height * 0.028)))
                pygame.draw.circle(surface, (*CHINESE_GOLD, 50), (x + int(cloud_step_x * 0.17), y - int(cloud_step_y * 0.05)), max(16, int(rect.height * 0.02)))
                pygame.draw.circle(surface, (*CHINESE_GOLD, 50), (x + int(cloud_step_x * 0.27), y), max(20, int(rect.height * 0.024)))

        # Colonnes/piliers chinois avec motifs
        side_padding = int(rect.width * 0.05)
        col_count = max(5, int(rect.width / 380))
        spacing = (rect.width - 2 * side_padding)
        col_width = max(50, int(rect.width * 0.032))
        top_margin = int(rect.height * 0.06)
        for i in range(col_count):
            x = int(side_padding + i * (spacing / (col_count - 1)))
            # Pilier rouge et or
            pillar_rect = pygame.Rect(x, top_margin, col_width, rect.height - 2 * top_margin)
            GraphicsCore.draw_gradient_rect(surface, pillar_rect, CHINESE_RED, DARK_CHINESE_RED, False)
            pygame.draw.rect(surface, CHINESE_GOLD, pillar_rect, 4)

            # Motifs circulaires dorés (porte-bonheur)
            for y in [int(rect.height * v) for v in (0.14, 0.30, 0.46, 0.62)]:
                pygame.draw.circle(surface, CHINESE_GOLD, (x + col_width // 2, y), max(16, int(rect.height * 0.022)), 3)
                pygame.draw.circle(surface, CHINESE_GOLD, (x + col_width // 2, y), max(10, int(rect.height * 0.014)), 2)

            # Chapiteau doré
            capital = pygame.Rect(x - int(col_width * 0.16), top_margin - int(rect.height * 0.01), int(col_width * 1.32), int(rect.height * 0.045))
            GraphicsCore.draw_gradient_rect(surface, capital, CHINESE_GOLD, GOLD, True)
            pygame.draw.rect(surface, CHINESE_RED, capital, 2)

        # Dragons stylisés (symboles)
        font_dragon = pygame.font.Font(None, max(170, int(rect.height * 0.18)))
        dragon_char = "龍"  # Dragon en chinois
        dragon_positions = [
            (int(rect.width * 0.15), int(rect.height * 0.22)),
            (int(rect.width * 0.55), int(rect.height * 0.46))
        ]
        for pos in dragon_positions:
            # Ombre
            text_shadow = font_dragon.render(dragon_char, True, BLACK)
            surface.blit(text_shadow, (pos[0] + 5, pos[1] + 5))
            # Texte principal
            text = font_dragon.render(dragon_char, True, CHINESE_GOLD)
            surface.blit(text, pos)

        # Lanternes suspendues
        for x in [int(rect.width * v) for v in (0.18, 0.38, 0.58)]:
            y = int(rect.height * 0.07)
            # Corde
            pygame.draw.line(surface, GOLD, (x, 20), (x, y), 2)
            # Lanterne
            lantern_rect = pygame.Rect(x - int(rect.width * 0.015), y, int(rect.width * 0.03), int(rect.height * 0.06))
            GraphicsCore.draw_gradient_rect(surface, lantern_rect, CHINESE_GOLD, GOLD, True)
            pygame.draw.rect(surface, CHINESE_RED, lantern_rect, 3)
            # Gland décoratif
            pygame.draw.circle(surface, GOLD, (x, y + int(rect.height * 0.065)), 8)

    @staticmethod
    def _draw_maya(surface, rect):
        """Dessine le fond maya (jungle et pyramide)."""
        # Fond jungle avec dégradé vert
        GraphicsCore.draw_gradient_rect(surface, rect, DARK_JUNGLE, JUNGLE_GREEN, True)

        # Feuillage en arrière-plan
        for i in range(30):
            x = (i * max(80, int(rect.width * 0.05))) % rect.width
            y = (i * max(40, int(rect.height * 0.045))) % rect.height
            # Feuilles tropicales stylisées
            pygame.draw.ellipse(surface, (*FOREST_GREEN, 80), (x, y, int(rect.width * 0.032), int(rect.height * 0.028)))
            pygame.draw.ellipse(surface, (*JUNGLE_GREEN, 80), (x + int(rect.width * 0.006), y - int(rect.height * 0.009), int(rect.width * 0.026), int(rect.height * 0.024)))

        # Pyramide en arrière-plan (escaliers stylisés)
        pyramid_center = rect.width // 2
        base_step_w = int(rect.width * 0.28)
        step_h = int(rect.height * 0.055)
        for i in range(5):
            y = int(rect.height * 0.09) + i * int(rect.height * 0.065)
            w = base_step_w - i * int(rect.width * 0.04)
            step_rect = pygame.Rect(pyramid_center - w // 2, y, w, step_h)
            GraphicsCore.draw_gradient_rect(surface, step_rect, MAYA_STONE, DARK_STONE, False)
            pygame.draw.rect(surface, DARK_JUNGLE, step_rect, 3)

        # Stèles mayas sur les côtés
        for x in [100, rect.width - 140]:
            stele_rect = pygame.Rect(x, 150, 60, rect.height - 300)
            GraphicsCore.draw_gradient_rect(surface, stele_rect, MAYA_STONE, STONE_COLOR, False)
            pygame.draw.rect(surface, DARK_STONE, stele_rect, 3)

            # Glyphes mayas gravés
            font_glyph = pygame.font.Font(None, 60)
            glyphs = ["●", "■", "▲", "◆"]
            for i, glyph in enumerate(glyphs):
                y = 200 + i * 120
                # Gravure
                glyph_shadow = font_glyph.render(glyph, True, BLACK)
                surface.blit(glyph_shadow, (x + 12, y + 2))
                glyph_text = font_glyph.render(glyph, True, TURQUOISE)
                surface.blit(glyph_text, (x + 10, y))

        # Symboles mayas GÉANTS (système de numération)
        font_huge = pygame.font.Font(None, 160)
        maya_symbols = ["●", "——", "●●●"]
        for i, symbol in enumerate(maya_symbols):
            x = 350 + i * 280
            y = 450
            # Ombre pierre
            shadow = font_huge.render(symbol, True, DARK_STONE)
            surface.blit(shadow, (x + 4, y + 4))
            # Symbole turquoise
            text = font_huge.render(symbol, True, TURQUOISE)
            surface.blit(text, (x, y))

        # Lianes suspendues
        for x in [200, 450, 750, 1000]:
            # Liane sinueuse
            points = [(x, 0), (x - 10, 150), (x + 10, 300), (x - 5, 450), (x, rect.height)]
            pygame.draw.lines(surface, FOREST_GREEN, False, points, 4)
            pygame.draw.lines(surface, DARK_JUNGLE, False, points, 2)
