"""
Package graphique du jeu.

Ce package regroupe tous les modules de rendu graphique :
- core : Fonctions de base (dégradés, textures)
- ui : Éléments d'interface utilisateur (boutons, panneaux)
- themes : Fonds thématiques par civilisation
"""

from src.graphics.core import GraphicsCore
from src.graphics.ui import GraphicsUI
from src.graphics.themes import GraphicsThemes


class GraphicsEngine:
    """
    Moteur de rendu graphique unifié.

    Cette classe centralise tous les modules graphiques et
    expose leurs méthodes via une interface unifiée.
    """

    # Fonctions de base (core)
    draw_gradient_rect = staticmethod(GraphicsCore.draw_gradient_rect)
    draw_stone_texture = staticmethod(GraphicsCore.draw_stone_texture)
    draw_wood_texture = staticmethod(GraphicsCore.draw_wood_texture)

    # Éléments de jeu (core)
    draw_ornate_door = staticmethod(GraphicsCore.draw_ornate_door)
    draw_glowing_item = staticmethod(GraphicsCore.draw_glowing_item)
    draw_ornate_altar = staticmethod(GraphicsCore.draw_ornate_altar)
    draw_player_with_shadow = staticmethod(GraphicsCore.draw_player_with_shadow)

    # Interface utilisateur (ui)
    draw_fancy_button = staticmethod(GraphicsUI.draw_fancy_button)
    draw_ui_panel = staticmethod(GraphicsUI.draw_ui_panel)
    draw_room_banner = staticmethod(GraphicsUI.draw_room_banner)

    # Fonds thématiques (themes)
    draw_themed_background = staticmethod(GraphicsThemes.draw_themed_background)
