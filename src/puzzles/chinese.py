"""
Énigme chinoise - Le Zodiaque Chinois.
"""

import pygame
from typing import Dict, Optional, List, Tuple
from src.constants import *
from src.graphics import GraphicsEngine
from src.puzzles.base import Puzzle


class ChinesePuzzle(Puzzle):
    """Énigme de la salle chinoise : correspondance d'animaux du zodiaque."""

    def __init__(self):
        super().__init__(
            "Le Zodiaque Chinois",
            "Associez les années à leurs animaux correspondants",
            "chinese"
        )
        # Années réelles et leurs animaux
        self.pairs = {
            "2020": "Rat",
            "2023": "Lapin",
            "2024": "Dragon"
        }
        self.animals = ["Rat", "Bœuf", "Tigre", "Lapin", "Dragon", "Serpent"]
        self.selected_pairs: Dict[str, Optional[str]] = {year: None for year in self.pairs.keys()}
        self.year_buttons: List[Tuple[pygame.Rect, str]] = []
        self.animal_buttons: List[Tuple[pygame.Rect, str]] = []
        self.selected_year: Optional[str] = None
        self.validate_button: Optional[pygame.Rect] = None
        self.reset_button: Optional[pygame.Rect] = None

    def activate(self):
        super().activate()
        self.selected_pairs = {year: None for year in self.pairs.keys()}
        self.selected_year = None

    def draw(self, screen: pygame.Surface):
        """Dessine l'interface de l'énigme chinoise."""
        # Fond semi-transparent
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((*BLACK, 220))
        screen.blit(overlay, (0, 0))

        # Panneau principal
        panel_rect = pygame.Rect(150, 60, SCREEN_WIDTH - 300, SCREEN_HEIGHT - 120)
        GraphicsEngine.draw_ui_panel(screen, panel_rect, self.name)

        font_text = pygame.font.Font(None, 28)

        desc = font_text.render("Associez chaque année à son animal du zodiaque", True, CHINESE_GOLD)
        screen.blit(desc, (SCREEN_WIDTH // 2 - desc.get_width() // 2, 140))

        # Colonne des années
        self.year_buttons = []
        start_x_years = SCREEN_WIDTH // 2 - 350
        year_label = font_text.render("ANNÉES:", True, WHITE)
        screen.blit(year_label, (start_x_years + 50, 200))

        for i, year in enumerate(sorted(self.pairs.keys())):
            button_rect = pygame.Rect(start_x_years, 250 + i * 90, 200, 60)
            self.year_buttons.append((button_rect, year))
            is_selected = self.selected_year == year

            # Afficher l'année et l'animal associé
            display_text = year
            if self.selected_pairs[year]:
                display_text += f"\n→ {self.selected_pairs[year]}"

            GraphicsEngine.draw_fancy_button(screen, button_rect, year, is_selected, True)

            # Afficher l'animal associé si présent
            if self.selected_pairs[year]:
                animal_surface = font_text.render(f"→ {self.selected_pairs[year]}", True, JADE_GREEN)
                screen.blit(animal_surface, (button_rect.right + 10, button_rect.centery - 12))

        # Colonne des animaux
        self.animal_buttons = []
        start_x_animals = SCREEN_WIDTH // 2 + 120
        animal_label = font_text.render("ANIMAUX:", True, WHITE)
        screen.blit(animal_label, (start_x_animals + 30, 200))

        for i, animal in enumerate(self.animals):
            button_rect = pygame.Rect(start_x_animals, 250 + i * 60, 200, 50)
            self.animal_buttons.append((button_rect, animal))
            # Griser si déjà utilisé
            is_used = animal in self.selected_pairs.values()
            GraphicsEngine.draw_fancy_button(screen, button_rect, animal, is_used, not is_used or self.selected_year)

        # Boutons de contrôle
        self.reset_button = pygame.Rect(SCREEN_WIDTH // 2 - 280, 640, 180, 50)
        GraphicsEngine.draw_fancy_button(screen, self.reset_button, "Réinitialiser", False, True)

        self.validate_button = pygame.Rect(SCREEN_WIDTH // 2 + 100, 640, 180, 50)
        is_valid = all(v is not None for v in self.selected_pairs.values())
        GraphicsEngine.draw_fancy_button(screen, self.validate_button, "Valider", False, is_valid)

    def handle_event(self, event):
        """Gère les clics sur l'interface."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos

            # Clics sur les années
            for button_rect, year in self.year_buttons:
                if button_rect.collidepoint(mouse_pos):
                    self.selected_year = year if self.selected_year != year else None
                    return None

            # Clics sur les animaux
            if self.selected_year:
                for button_rect, animal in self.animal_buttons:
                    if button_rect.collidepoint(mouse_pos):
                        # Retirer l'animal d'autres années si déjà assigné
                        for y in self.selected_pairs:
                            if self.selected_pairs[y] == animal:
                                self.selected_pairs[y] = None
                        # Assigner à l'année sélectionnée
                        self.selected_pairs[self.selected_year] = animal
                        self.selected_year = None
                        return None

            # Bouton reset
            if self.reset_button and self.reset_button.collidepoint(mouse_pos):
                self.selected_pairs = {year: None for year in self.pairs.keys()}
                self.selected_year = None
                return None

            # Bouton valider
            if self.validate_button and self.validate_button.collidepoint(mouse_pos):
                if all(v is not None for v in self.selected_pairs.values()):
                    return self.check_solution(self.selected_pairs)

        return None

    def check_solution(self, answer) -> bool:
        """Vérifie si les associations sont correctes."""
        return answer == self.pairs

