"""
Énigme maya - Les Glyphes Mayas.
"""

import pygame
from typing import Optional, List, Tuple
from src.constants import *
from src.graphics import GraphicsEngine
from src.puzzles.base import Puzzle


class MayaPuzzle(Puzzle):
    """Énigme de la salle maya : système de numération maya."""

    def __init__(self):
        super().__init__(
            "Les Glyphes Mayas",
            "Déchiffrez le système de numération maya",
            "maya"
        )
        # Représentation maya: • = 1, — = 5
        # Montrer 7 (— ••) et demander de trouver 13 (— — •••)
        self.question_number = 7
        self.target_number = 13
        self.question_display = "— ••"  # 5 + 2 = 7

        self.options = [
            ("— — •••", 13),    # Correct: 5 + 5 + 3
            ("— — ——", 15),     # 5 + 5 + 5
            ("— •••", 8),       # 5 + 3
            ("•••••••••••••", 13), # 13 points
        ]
        self.correct_answer = "— — •••"
        self.selected_answer: Optional[str] = None
        self.buttons: List[Tuple[pygame.Rect, str, int]] = []
        self.validate_button: Optional[pygame.Rect] = None

    def activate(self):
        super().activate()
        self.selected_answer = None

    def draw(self, screen: pygame.Surface):
        """Dessine l'interface de l'énigme maya."""
        # Fond semi-transparent
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((*BLACK, 220))
        screen.blit(overlay, (0, 0))

        # Panneau principal
        panel_rect = pygame.Rect(150, 80, SCREEN_WIDTH - 300, SCREEN_HEIGHT - 160)
        GraphicsEngine.draw_ui_panel(screen, panel_rect, self.name)

        font_text = pygame.font.Font(None, 28)
        font_glyphs = pygame.font.Font(None, 48)

        desc = font_text.render("Déchiffrez le système de numération des Mayas", True, TURQUOISE)
        screen.blit(desc, (SCREEN_WIDTH // 2 - desc.get_width() // 2, 150))

        # Explication
        legend = font_text.render("• = 1     — = 5", True, JUNGLE_GREEN)
        screen.blit(legend, (SCREEN_WIDTH // 2 - legend.get_width() // 2, 190))

        # Question
        question = font_text.render(f"Si   {self.question_display}   représente   {self.question_number}", True, WHITE)
        screen.blit(question, (SCREEN_WIDTH // 2 - question.get_width() // 2, 250))

        question2 = font_text.render(f"Alors quel glyphe représente   {self.target_number}  ?", True, WHITE)
        screen.blit(question2, (SCREEN_WIDTH // 2 - question2.get_width() // 2, 290))

        # Boutons des options
        self.buttons = []
        start_y = 360
        for i, (glyph, value) in enumerate(self.options):
            button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 200, start_y + i * 80, 400, 65)
            self.buttons.append((button_rect, glyph, value))
            is_selected = self.selected_answer == glyph

            GraphicsEngine.draw_fancy_button(screen, button_rect, "", is_selected, True)

            # Afficher le glyphe
            glyph_surface = font_glyphs.render(glyph, True, JUNGLE_GREEN if not is_selected else TURQUOISE)
            glyph_rect = glyph_surface.get_rect(center=button_rect.center)
            screen.blit(glyph_surface, glyph_rect)

        # Bouton valider
        self.validate_button = pygame.Rect(SCREEN_WIDTH // 2 - 100, 650, 200, 50)
        is_valid = self.selected_answer is not None
        GraphicsEngine.draw_fancy_button(screen, self.validate_button, "Valider", False, is_valid)

    def handle_event(self, event):
        """Gère les clics sur l'interface."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos

            # Clics sur les options
            for button_rect, glyph, value in self.buttons:
                if button_rect.collidepoint(mouse_pos):
                    self.selected_answer = glyph
                    return None

            # Bouton valider
            if self.validate_button and self.validate_button.collidepoint(mouse_pos):
                if self.selected_answer:
                    return self.check_solution(self.selected_answer)

        return None

    def check_solution(self, answer) -> bool:
        """Vérifie si la réponse est correcte."""
        return answer == self.correct_answer
