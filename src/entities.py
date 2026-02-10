"""
Module des entités du jeu (joueur, objets interactifs, portes).
"""

import pygame
from enum import Enum
from dataclasses import dataclass
from typing import Optional, Tuple
from src.constants import *
from src.graphics import GraphicsEngine


class Direction(Enum):
    """Énumération des directions de déplacement du joueur."""
    UP = 0      # Direction vers le haut
    DOWN = 1    # Direction vers le bas
    LEFT = 2    # Direction vers la gauche
    RIGHT = 3   # Direction vers la droite


@dataclass
class Item:
    """
    Représente un objet collectable dans le jeu.

    Attributes:
        name (str): Nom de l'objet (ex: "Clé Grecque")
        description (str): Description de l'objet
        item_type (str): Type de l'objet (ex: "key", "artifact")

    Note:
        Utilise __eq__ et __hash__ pour éviter les doublons dans l'inventaire
    """
    name: str
    description: str
    item_type: str

    def __eq__(self, other):
        """
        Compare deux objets par leur nom.

        Args:
            other: Objet à comparer

        Returns:
            bool: True si les noms sont identiques
        """
        if isinstance(other, Item):
            return self.name == other.name
        return False

    def __hash__(self):
        """
        Calcule le hash de l'objet basé sur son nom.

        Returns:
            int: Hash du nom de l'objet
        """
        return hash(self.name)


class Player:
    """
    Classe représentant le joueur (archéologue).

    Gère le déplacement, l'inventaire et la direction du personnage.

    Attributes:
        x (int): Position X du joueur
        y (int): Position Y du joueur
        width (int): Largeur du sprite
        height (int): Hauteur du sprite
        speed (int): Vitesse de déplacement (pixels/frame)
        inventory (list): Liste des objets possédés
        direction (Direction): Direction actuelle du regard
    """

    def __init__(self, x: int, y: int):
        """
        Initialise le joueur à une position donnée.

        Args:
            x (int): Position initiale X
            y (int): Position initiale Y
        """
        self.x = x
        self.y = y
        self.width = PLAYER_SIZE
        self.height = PLAYER_SIZE
        self.speed = PLAYER_SPEED
        self.inventory = []  # Inventaire vide au départ
        self.direction = Direction.DOWN  # Regarde vers le bas initialement

    def move(self, dx: int, dy: int, room):
        """
        Déplace le joueur si aucune collision détectée.

        Vérifie les collisions avec les murs et objets avant de déplacer.
        Met à jour automatiquement la direction en fonction du mouvement.

        Args:
            dx (int): Déplacement horizontal (négatif = gauche, positif = droite)
            dy (int): Déplacement vertical (négatif = haut, positif = bas)
            room (Room): Salle actuelle pour vérifier les collisions
        """
        new_x = self.x + dx
        new_y = self.y + dy

        if not room.is_colliding(new_x, new_y, self.width, self.height):
            self.x = new_x
            self.y = new_y

            if dx > 0:
                self.direction = Direction.RIGHT
            elif dx < 0:
                self.direction = Direction.LEFT
            elif dy > 0:
                self.direction = Direction.DOWN
            elif dy < 0:
                self.direction = Direction.UP

    def add_item(self, item: Item) -> bool:
        """
        Ajoute un objet à l'inventaire si pas déjà présent.

        Args:
            item (Item): Objet à ajouter

        Returns:
            bool: True si l'objet a été ajouté, False si déjà présent
        """
        if item not in self.inventory:
            self.inventory.append(item)
            return True
        return False

    def has_item(self, item_name: str) -> bool:
        """
        Vérifie si le joueur possède un objet par son nom.

        Args:
            item_name (str): Nom de l'objet recherché

        Returns:
            bool: True si l'objet est dans l'inventaire
        """
        return any(item.name == item_name for item in self.inventory)

    def remove_item(self, item_name: str):
        """
        Retire un objet de l'inventaire par son nom.

        Args:
            item_name (str): Nom de l'objet à retirer

        Note:
            Ne fait rien si l'objet n'existe pas dans l'inventaire
        """
        self.inventory = [item for item in self.inventory if item.name != item_name]

    def draw(self, screen: pygame.Surface, frame_count: int = 0):
        """
        Dessine le joueur avec graphismes détaillés.

        Affiche le personnage avec chapeau, sac à dos, ombre portée
        et yeux orientés selon la direction.

        Args:
            screen (pygame.Surface): Surface d'affichage
            frame_count (int): Compteur de frames pour animations
        """
        direction_str = self.direction.name.lower()
        GraphicsEngine.draw_player_with_shadow(
            screen, self.x, self.y, self.width, self.height, direction_str
        )


class InteractiveObject:
    """Objet avec lequel le joueur peut interagir."""

    def __init__(self, x: int, y: int, width: int, height: int,
                 obj_type: str, name: str = "", theme: str = "neutral"):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.obj_type = obj_type
        self.name = name
        self.theme = theme
        # Les items (clés) sont inactifs au départ, activés après résolution de l'énigme
        self.is_active = False if obj_type == "item" else True

    def get_rect(self) -> pygame.Rect:
        """Retourne le rectangle de collision."""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def draw(self, screen: pygame.Surface, frame_count: int = 0):
        """Dessine l'objet avec graphismes améliorés."""
        if not self.is_active:
            return

        if self.obj_type == "item":
            center_x = self.x + self.width // 2
            center_y = self.y + self.height // 2
            GraphicsEngine.draw_glowing_item(screen, center_x, center_y, self.width // 2, GOLD, frame_count)

        elif self.obj_type == "puzzle_activator":
            rect = pygame.Rect(self.x, self.y, self.width, self.height)
            GraphicsEngine.draw_ornate_altar(screen, rect, self.theme)


class Door:
    """Porte reliant deux salles."""

    def __init__(self, x: int, y: int, width: int, height: int,
                 target_room: str, required_key: Optional[str] = None):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.target_room = target_room
        self.required_key = required_key
        self.is_locked = required_key is not None

    def get_rect(self) -> pygame.Rect:
        """Retourne le rectangle de collision."""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def unlock(self):
        """Déverrouille la porte."""
        self.is_locked = False

    def draw(self, screen: pygame.Surface):
        """Dessine la porte avec graphismes améliorés."""
        rect = pygame.Rect(self.x, self.y, self.width, self.height)
        GraphicsEngine.draw_ornate_door(screen, rect, self.is_locked)
