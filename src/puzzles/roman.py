"""
Énigme romaine - Les Chiffres de l'Empire.
"""

import pygame
from typing import Optional, List, Tuple
from src.constants import *
from src.graphics import GraphicsEngine
from src.puzzles.base import Puzzle


class RomanPuzzle(Puzzle):
    """Énigme de la salle romaine : chiffres romains."""

    def __init__(self):
        super().__init__(
            "Les Chiffres de l'Empire",
            "Résolvez l'équation en chiffres romains",
            "roman"
        )
        # Équation: XII + VIII = ? (12 + 8 = 20)
        self.question = "XII + VIII = ?"
        self.options = ["XX", "XV", "XXV", "XVIII", "XXX"]
        self.correct_answer = "XX"
        self.selected_answer: Optional[str] = None
        self.buttons: List[Tuple[pygame.Rect, str]] = []
        self.validate_button: Optional[pygame.Rect] = None

    def activate(self):
        super().activate()
        self.selected_answer = None

    def draw(self, screen: pygame.Surface):
        """Dessine l'interface de l'énigme romaine."""
        # Fond semi-transparent
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((*BLACK, 220))
        screen.blit(overlay, (0, 0))

        # Panneau principal
        panel_rect = pygame.Rect(200, 100, SCREEN_WIDTH - 400, SCREEN_HEIGHT - 200)
        GraphicsEngine.draw_ui_panel(screen, panel_rect, self.name)

        # Description
        font_title = pygame.font.Font(None, 48)
        font_text = pygame.font.Font(None, 32)

        desc = font_text.render("Résolvez cette équation de l'Empire Romain", True, MARBLE_WHITE)
        screen.blit(desc, (SCREEN_WIDTH // 2 - desc.get_width() // 2, int(SCREEN_HEIGHT * 0.18)))

        # Question
        question_surface = font_title.render(self.question, True, ROMAN_PURPLE)
        screen.blit(question_surface, (SCREEN_WIDTH // 2 - question_surface.get_width() // 2, int(SCREEN_HEIGHT * 0.26)))

        # Boutons des options
        self.buttons = []
        start_y = int(SCREEN_HEIGHT * 0.36)
        button_spacing = int(SCREEN_HEIGHT * 0.08)
        for i, option in enumerate(self.options):
            button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, start_y + i * button_spacing, 300, 55)
            self.buttons.append((button_rect, option))
            is_selected = self.selected_answer == option
            GraphicsEngine.draw_fancy_button(screen, button_rect, option, is_selected, True)

        # Bouton valider
        self.validate_button = pygame.Rect(SCREEN_WIDTH // 2 - 100, int(SCREEN_HEIGHT * 0.75), 200, 55)
        is_valid = self.selected_answer is not None
        GraphicsEngine.draw_fancy_button(screen, self.validate_button, "Valider", False, is_valid)

    def handle_event(self, event):
        """Gère les clics sur l'interface."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos

            # Clics sur les options
            for button_rect, option in self.buttons:
                if button_rect.collidepoint(mouse_pos):
                    self.selected_answer = option
                    return None

            # Bouton valider
            if self.validate_button and self.validate_button.collidepoint(mouse_pos):
                if self.selected_answer:
                    return self.check_solution(self.selected_answer)

        return None

    def check_solution(self, answer) -> bool:
        """Vérifie si la réponse est correcte."""
        return answer == self.correct_answer

