"""
Énigme nordique - Les Neuf Royaumes.
"""

import pygame
from typing import List, Optional
from src.constants import *
from src.graphics import GraphicsEngine
from src.puzzles.base import Puzzle


class NordicPuzzle(Puzzle):
    """Énigme de la salle nordique : les neuf royaumes."""

    def __init__(self):
        super().__init__(
            "Les Neuf Royaumes",
            "Identifiez les trois royaumes principaux d'Yggdrasil",
            "nordic"
        )
        self.realms = ["Asgard", "Midgard", "Jotunheim", "Helheim", "Vanaheim", "Niflheim"]
        self.realm_descriptions = [
            "Royaume des Ases",
            "Terre des Hommes",
            "Terre des Géants",
            "Royaume des Morts",
            "Royaume des Vanes",
            "Monde des Glaces"
        ]
        self.correct_realms = {"Asgard", "Midgard", "Jotunheim"}
        self.selected_realms: List[str] = []
        self.buttons: List[Tuple[pygame.Rect, str]] = []
        self.reset_button: Optional[pygame.Rect] = None
        self.validate_button: Optional[pygame.Rect] = None

    def activate(self):
        super().activate()
        self.selected_realms = []

    def draw(self, screen: pygame.Surface):
        """Dessine l'interface de l'énigme nordique."""
        # Fond semi-transparent
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((*BLACK, 220))
        screen.blit(overlay, (0, 0))

        # Panneau principal
        panel_rect = pygame.Rect(100, 50, SCREEN_WIDTH - 200, SCREEN_HEIGHT - 100)
        GraphicsEngine.draw_ui_panel(screen, panel_rect, self.name)

        # Description et indice
        font_text = pygame.font.Font(None, 28)
        desc = font_text.render("Sélectionnez les trois royaumes principaux reliés par Yggdrasil", True, LIGHT_ICE)
        screen.blit(desc, (SCREEN_WIDTH // 2 - desc.get_width() // 2, 140))

        hint = font_text.render("Indice : Dieux, Humains, Géants", True, GOLD)
        screen.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2, 175))

        # Boutons des royaumes
        self.buttons = []
        start_y = 230
        cols = 2
        for i, (realm, desc) in enumerate(zip(self.realms, self.realm_descriptions)):
            col = i % cols
            row = i // cols
            button_rect = pygame.Rect(
                SCREEN_WIDTH // 2 - 380 + col * 400,
                start_y + row * 85,
                360, 70
            )

            is_selected = realm in self.selected_realms
            self.buttons.append((button_rect, realm))
            GraphicsEngine.draw_fancy_button(screen, button_rect, f"{realm}", is_selected, True)

            # Description
            desc_surface = font_text.render(desc, True, LIGHT_GRAY if not is_selected else WHITE)
            desc_rect = desc_surface.get_rect(center=(button_rect.centerx, button_rect.centery + 20))
            screen.blit(desc_surface, desc_rect)

        # Compteur
        count_text = font_text.render(f"Sélectionnés : {len(self.selected_realms)} / 3", True, ICE_COLOR)
        screen.blit(count_text, (SCREEN_WIDTH // 2 - count_text.get_width() // 2, 600))

        # Boutons de contrôle
        self.reset_button = pygame.Rect(SCREEN_WIDTH // 2 - 350, 660, 180, 55)
        GraphicsEngine.draw_fancy_button(screen, self.reset_button, "Réinitialiser", False, True)

        self.validate_button = pygame.Rect(SCREEN_WIDTH // 2 + 170, 660, 180, 55)
        is_valid = len(self.selected_realms) == 3
        GraphicsEngine.draw_fancy_button(screen, self.validate_button, "Valider", False, is_valid)

    def handle_event(self, event):
        """Gère les clics sur l'interface."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos

            # Clics sur les royaumes
            for button_rect, realm in self.buttons:
                if button_rect.collidepoint(mouse_pos):
                    if realm in self.selected_realms:
                        self.selected_realms.remove(realm)
                    elif len(self.selected_realms) < 3:
                        self.selected_realms.append(realm)
                    return None

            # Bouton reset
            if self.reset_button and self.reset_button.collidepoint(mouse_pos):
                self.selected_realms = []
                return None

            # Bouton valider
            if self.validate_button and self.validate_button.collidepoint(mouse_pos):
                if len(self.selected_realms) == 3:
                    return self.check_solution(set(self.selected_realms))

        return None

    def check_solution(self, answer) -> bool:
        """Vérifie si les royaumes sont corrects."""
        return answer == self.correct_realms

