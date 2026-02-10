"""
Énigme grecque - L'Ordre des Olympiens.
"""

import pygame
from typing import List, Optional, Tuple
from src.constants import *
from src.graphics import GraphicsEngine
from src.puzzles.base import Puzzle


class GreekPuzzle(Puzzle):
    """Énigme de la salle grecque : ordre des Olympiens."""

    def __init__(self):
        super().__init__(
            "L'Ordre des Olympiens",
            "Placez les trois frères olympiens dans le bon ordre",
            "greek"
        )
        self.gods = ["Zeus", "Poséidon", "Hadès", "Athéna", "Arès"]
        self.correct_order = ["Zeus", "Poséidon", "Hadès"]
        self.selected_order: List[str] = []
        self.buttons: List[Tuple[pygame.Rect, str]] = []
        self.reset_button: Optional[pygame.Rect] = None
        self.validate_button: Optional[pygame.Rect] = None

    def activate(self):
        super().activate()
        self.selected_order = []

    def draw(self, screen: pygame.Surface):
        """Dessine l'interface de l'énigme grecque."""
        # Fond semi-transparent
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((*BLACK, 220))
        screen.blit(overlay, (0, 0))

        # Panneau principal
        panel_rect = pygame.Rect(150, 60, SCREEN_WIDTH - 300, SCREEN_HEIGHT - 120)
        GraphicsEngine.draw_ui_panel(screen, panel_rect, self.name)

        # Description
        font_text = pygame.font.Font(None, 30)
        desc = font_text.render("Choisissez les trois frères qui se partagèrent le monde", True, LIGHT_BLUE)
        screen.blit(desc, (SCREEN_WIDTH // 2 - desc.get_width() // 2, 160))

        # Boutons des dieux
        self.buttons = []
        start_y = 240
        available_gods = [god for god in self.gods if god not in self.selected_order]

        for i, god in enumerate(available_gods):
            button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 180, start_y + i * 70, 360, 55)
            self.buttons.append((button_rect, god))
            GraphicsEngine.draw_fancy_button(screen, button_rect, god, False, True)

        # Ordre sélectionné
        selection_text = " → ".join(self.selected_order) if self.selected_order else "Cliquez pour sélectionner..."
        selected_display = font_text.render(selection_text, True, GOLD)
        screen.blit(selected_display, (SCREEN_WIDTH // 2 - selected_display.get_width() // 2, 620))

        # Boutons de contrôle
        self.reset_button = pygame.Rect(SCREEN_WIDTH // 2 - 350, 680, 180, 55)
        GraphicsEngine.draw_fancy_button(screen, self.reset_button, "Réinitialiser", False, True)

        self.validate_button = pygame.Rect(SCREEN_WIDTH // 2 + 170, 680, 180, 55)
        is_valid = len(self.selected_order) == 3
        GraphicsEngine.draw_fancy_button(screen, self.validate_button, "Valider", False, is_valid)

    def handle_event(self, event):
        """Gère les clics sur l'interface."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos

            # Clics sur les dieux
            for button_rect, god in self.buttons:
                if button_rect.collidepoint(mouse_pos) and len(self.selected_order) < 3:
                    self.selected_order.append(god)
                    return None

            # Bouton reset
            if self.reset_button and self.reset_button.collidepoint(mouse_pos):
                self.selected_order = []
                return None

            # Bouton valider
            if self.validate_button and self.validate_button.collidepoint(mouse_pos):
                if len(self.selected_order) == 3:
                    return self.check_solution(self.selected_order)

        return None

    def check_solution(self, answer) -> bool:
        """Vérifie si l'ordre est correct."""
        return answer == self.correct_order
