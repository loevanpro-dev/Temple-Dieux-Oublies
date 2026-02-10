#!/usr/bin/env python3
"""
Le Temple des Dieux Oubliés
Un jeu d'aventure et d'énigmes en Pygame

Projet scolaire - Architecture modulaire
"""

import pygame
from src.game import Game


def main():
    """Point d'entrée du jeu."""
    pygame.init()

    game = Game()
    game.run()


if __name__ == "__main__":
    main()
