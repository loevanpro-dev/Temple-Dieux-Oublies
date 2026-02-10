"""
Énigme égyptienne - Les Hiéroglyphes Sacrés.
"""

import pygame
from typing import List, Optional
from src.constants import *
from src.graphics import GraphicsEngine
from src.puzzles.base import Puzzle


class EgyptianPuzzle(Puzzle):
    """Énigme de la salle égyptienne : hiéroglyphes sacrés."""

    def __init__(self):
        super().__init__(
            "Les Hiéroglyphes Sacrés",
            "Trouvez la combinaison correcte des symboles égyptiens",
            "egyptian"
        )
        self.symbols = ["☥", "𓂀", "𓁹", "𓆣"]
        self.symbol_names = ["Ankh (Vie)", "Homme", "Œil d'Horus", "Scarabée"]
        self.correct_code = ["☥", "𓁹", "𓆣"]
        self.selected_code: List[str] = []
        self.buttons: List[Tuple[pygame.Rect, str]] = []
        self.reset_button: Optional[pygame.Rect] = None
        self.validate_button: Optional[pygame.Rect] = None

    def activate(self):
        super().activate()
        self.selected_code = []

    def draw(self, screen: pygame.Surface):
        """Dessine l'interface de l'énigme égyptienne."""
        # Fond semi-transparent
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((*BLACK, 220))
        screen.blit(overlay, (0, 0))

        # Panneau principal
        panel_rect = pygame.Rect(150, 60, SCREEN_WIDTH - 300, SCREEN_HEIGHT - 120)
        GraphicsEngine.draw_ui_panel(screen, panel_rect, self.name)

        # Description et indice
        font_text = pygame.font.Font(None, 30)
        desc = font_text.render("Trouvez les trois symboles dans le bon ordre", True, SAND_COLOR)
        screen.blit(desc, (SCREEN_WIDTH // 2 - desc.get_width() // 2, 150))

        hint = font_text.render("Indice : Vie, Protection, Renaissance", True, GOLD)
        screen.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2, 190))

        # Boutons des symboles
        font_symbols = pygame.font.Font(None, 80)
        self.buttons = []
        start_x = SCREEN_WIDTH // 2 - 280
        for i, (symbol, name) in enumerate(zip(self.symbols, self.symbol_names)):
            button_rect = pygame.Rect(start_x + i * 145, 280, 120, 120)
            self.buttons.append((button_rect, symbol))

            # Bouton avec symbole
            GraphicsEngine.draw_fancy_button(screen, button_rect, "", False, True)
            symbol_surface = font_symbols.render(symbol, True, GOLD)
            symbol_rect = symbol_surface.get_rect(center=button_rect.center)
            screen.blit(symbol_surface, symbol_rect)

            # Nom du symbole
            name_surface = font_text.render(name.split("(")[0].strip(), True, WHITE)
            name_rect = name_surface.get_rect(center=(button_rect.centerx, button_rect.bottom + 20))
            screen.blit(name_surface, name_rect)

        # Code sélectionné
        code_display = "  ".join(self.selected_code) if self.selected_code else "___  ___  ___"
        font_display = pygame.font.Font(None, 100)
        code_surface = font_display.render(code_display, True, GOLD)
        screen.blit(code_surface, (SCREEN_WIDTH // 2 - code_surface.get_width() // 2, 500))

        # Boutons de contrôle
        self.reset_button = pygame.Rect(SCREEN_WIDTH // 2 - 350, 650, 180, 55)
        GraphicsEngine.draw_fancy_button(screen, self.reset_button, "Réinitialiser", False, True)

        self.validate_button = pygame.Rect(SCREEN_WIDTH // 2 + 170, 650, 180, 55)
        is_valid = len(self.selected_code) == 3
        GraphicsEngine.draw_fancy_button(screen, self.validate_button, "Valider", False, is_valid)

    def handle_event(self, event):
        """Gère les clics sur l'interface."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos

            # Clics sur les symboles
            for button_rect, symbol in self.buttons:
                if button_rect.collidepoint(mouse_pos) and len(self.selected_code) < 3:
                    self.selected_code.append(symbol)
                    return None

            # Bouton reset
            if self.reset_button and self.reset_button.collidepoint(mouse_pos):
                self.selected_code = []
                return None

            # Bouton valider
            if self.validate_button and self.validate_button.collidepoint(mouse_pos):
                if len(self.selected_code) == 3:
                    return self.check_solution(self.selected_code)

        return None

    def check_solution(self, answer) -> bool:
        """Vérifie si le code est correct."""
        return answer == self.correct_code

