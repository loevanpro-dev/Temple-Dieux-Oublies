"""
Module de la classe de base pour les énigmes.
"""

import pygame


class Puzzle:
    """Classe de base pour les énigmes."""

    def __init__(self, name: str, description: str, theme: str):
        self.name = name
        self.description = description
        self.theme = theme
        self.is_solved = False
        self.is_active = False

    def activate(self):
        """Active l'énigme."""
        self.is_active = True

    def deactivate(self):
        """Désactive l'énigme."""
        self.is_active = False

    def solve(self):
        """Marque l'énigme comme résolue."""
        self.is_solved = True
        self.is_active = False

    def check_solution(self, answer) -> bool:
        """Vérifie si la réponse est correcte."""
        return False

    def draw(self, screen: pygame.Surface):
        """Dessine l'interface de l'énigme."""
        pass

    def handle_event(self, event):
        """Gère les événements de l'énigme."""
        pass
