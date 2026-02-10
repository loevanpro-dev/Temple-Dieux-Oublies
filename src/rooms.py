"""
Module de gestion des salles et environnements.
"""

import pygame
from typing import List, Optional
from src.constants import *
from src.entities import InteractiveObject, Door, Player
from src.graphics import GraphicsEngine


class Room:
    """Classe représentant une salle du temple."""

    def __init__(self, name: str, theme: str):
        self.name = name
        self.theme = theme
        self.walls: List[pygame.Rect] = []
        self.objects: List[InteractiveObject] = []
        self.doors: List[Door] = []
        self.puzzle = None
        self.visited = False

    def add_wall(self, x: int, y: int, width: int, height: int):
        """Ajoute un mur à la salle."""
        self.walls.append(pygame.Rect(x, y, width, height))

    def add_object(self, obj: InteractiveObject):
        """Ajoute un objet interactif."""
        self.objects.append(obj)

    def add_door(self, door: Door):
        """Ajoute une porte."""
        self.doors.append(door)

    def set_puzzle(self, puzzle):
        """Définit l'énigme de la salle."""
        self.puzzle = puzzle

    def is_colliding(self, x: int, y: int, width: int, height: int) -> bool:
        """Vérifie les collisions avec les murs et objets."""
        player_rect = pygame.Rect(x, y, width, height)

        for wall in self.walls:
            if player_rect.colliderect(wall):
                return True

        for obj in self.objects:
            if obj.is_active and obj.obj_type not in ["item", "puzzle_activator"]:
                if player_rect.colliderect(obj.get_rect()):
                    return True

        return False

    def get_nearby_object(self, player: Player, distance: int = INTERACTION_DISTANCE) -> Optional[InteractiveObject]:
        """Trouve l'objet le plus proche dans la distance d'interaction."""
        player_center_x = player.x + player.width // 2
        player_center_y = player.y + player.height // 2

        for obj in self.objects:
            if obj.is_active:
                obj_center_x = obj.x + obj.width // 2
                obj_center_y = obj.y + obj.height // 2
                dist = ((player_center_x - obj_center_x) ** 2 +
                       (player_center_y - obj_center_y) ** 2) ** 0.5
                if dist < distance:
                    return obj
        return None

    def get_nearby_door(self, player: Player, distance: int = INTERACTION_DISTANCE) -> Optional[Door]:
        """Trouve la porte la plus proche dans la distance d'interaction."""
        player_center_x = player.x + player.width // 2
        player_center_y = player.y + player.height // 2

        for door in self.doors:
            door_center_x = door.x + door.width // 2
            door_center_y = door.y + door.height // 2
            dist = ((player_center_x - door_center_x) ** 2 +
                   (player_center_y - door_center_y) ** 2) ** 0.5
            if dist < distance:
                return door
        return None

    def draw(self, screen: pygame.Surface, frame_count: int = 0):
        """Dessine la salle avec son thème."""
        # Fond thématique
        GraphicsEngine.draw_themed_background(screen, self.theme)

        # Murs avec texture
        for wall in self.walls:
            GraphicsEngine.draw_stone_texture(screen, wall)

        # Portes
        for door in self.doors:
            door.draw(screen)

        # Objets
        for obj in self.objects:
            obj.draw(screen, frame_count)


class RoomFactory:
    """Factory pour créer les salles du jeu."""

    @staticmethod
    def create_entrance() -> Room:
        """Crée la salle d'entrée."""
        room = Room("Entrée du Temple", "entrance")

        # Murs extérieurs
        room.add_wall(0, 0, SCREEN_WIDTH, WALL_THICKNESS)
        room.add_wall(0, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(SCREEN_WIDTH - WALL_THICKNESS, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(0, SCREEN_HEIGHT - WALL_THICKNESS, SCREEN_WIDTH, WALL_THICKNESS)

        # Piédestaux décoratifs
        room.add_object(InteractiveObject(220, 180, 80, 80, "pedestal", "Piédestal Ouest"))
        room.add_object(InteractiveObject(SCREEN_WIDTH - 300, 180, 80, 80, "pedestal", "Piédestal Est"))

        # Portes vers les salles thématiques
        # SEULE la porte Grecque est déverrouillée au départ !
        # Les autres nécessitent les clés obtenues en résolvant les énigmes

        # Mur du haut : 3 portes
        greek_door = Door(SCREEN_WIDTH // 2 - 500, WALL_THICKNESS, 120, 40, "greek", None)  # DÉVERROUILLÉE
        roman_door = Door(SCREEN_WIDTH // 2 - 60, WALL_THICKNESS, 120, 40, "roman", "Clé Grecque")  # Nécessite clé grecque
        chinese_door = Door(SCREEN_WIDTH // 2 + 380, WALL_THICKNESS, 120, 40, "chinese", "Clé Romaine")  # Nécessite clé romaine

        # Mur de gauche
        egyptian_door = Door(WALL_THICKNESS, SCREEN_HEIGHT // 2 - 60, 40, 120, "egyptian", "Clé Chinoise")  # Nécessite clé chinoise

        # Mur de droite
        nordic_door = Door(SCREEN_WIDTH - WALL_THICKNESS - 40, SCREEN_HEIGHT // 2 - 60, 40, 120, "nordic", "Clé Égyptienne")  # Nécessite clé égyptienne

        # Mur du bas
        maya_door = Door(SCREEN_WIDTH // 2 - 60, SCREEN_HEIGHT - WALL_THICKNESS - 40, 120, 40, "maya", "Clé Nordique")  # Nécessite clé nordique

        # Porte de sortie finale (au centre) - se déverrouille quand tout est complété
        exit_door = Door(SCREEN_WIDTH // 2 - 60, SCREEN_HEIGHT // 2 - 60, 120, 120, "exit", "__COMPLETE_GAME__")

        room.add_door(greek_door)
        room.add_door(egyptian_door)
        room.add_door(nordic_door)
        room.add_door(roman_door)
        room.add_door(chinese_door)
        room.add_door(maya_door)
        room.add_door(exit_door)

        return room

    @staticmethod
    def create_greek_room() -> Room:
        """Crée la salle grecque."""
        room = Room("Sanctuaire d'Olympe", "greek")

        # Murs extérieurs
        room.add_wall(0, 0, SCREEN_WIDTH, WALL_THICKNESS)
        room.add_wall(0, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(SCREEN_WIDTH - WALL_THICKNESS, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(0, SCREEN_HEIGHT - WALL_THICKNESS, SCREEN_WIDTH, WALL_THICKNESS)

        # Autel central
        room.add_object(InteractiveObject(
            SCREEN_WIDTH // 2 - 60, int(SCREEN_HEIGHT * 0.2), 120, 120,
            "puzzle_activator", "Autel d'Olympe", "greek"
        ))

        # Artefact grec (clé)
        room.add_object(InteractiveObject(220, 350, 50, 50, "item", "Clé Grecque", "greek"))

        # Porte de sortie
        room.add_door(Door(SCREEN_WIDTH // 2 - 40, SCREEN_HEIGHT - WALL_THICKNESS - 30, 80, 30, "entrance", None))

        return room

    @staticmethod
    def create_egyptian_room() -> Room:
        """Crée la salle égyptienne."""
        room = Room("Tombeau des Pharaons", "egyptian")

        # Murs extérieurs
        room.add_wall(0, 0, SCREEN_WIDTH, WALL_THICKNESS)
        room.add_wall(0, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(SCREEN_WIDTH - WALL_THICKNESS, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(0, SCREEN_HEIGHT - WALL_THICKNESS, SCREEN_WIDTH, WALL_THICKNESS)

        # Sarcophage central
        room.add_object(InteractiveObject(
            SCREEN_WIDTH // 2 - 80, int(SCREEN_HEIGHT * 0.25), 160, 140,
            "puzzle_activator", "Sarcophage Sacré", "egyptian"
        ))

        # Artefact égyptien (clé)
        room.add_object(InteractiveObject(850, 450, 50, 50, "item", "Clé Égyptienne", "egyptian"))

        # Porte de sortie
        room.add_door(Door(SCREEN_WIDTH - WALL_THICKNESS - 30, SCREEN_HEIGHT // 2 - 40, 30, 80, "entrance", None))

        return room

    @staticmethod
    def create_nordic_room() -> Room:
        """Crée la salle nordique."""
        room = Room("Sanctuaire d'Asgard", "nordic")

        # Murs extérieurs
        room.add_wall(0, 0, SCREEN_WIDTH, WALL_THICKNESS)
        room.add_wall(0, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(SCREEN_WIDTH - WALL_THICKNESS, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(0, SCREEN_HEIGHT - WALL_THICKNESS, SCREEN_WIDTH, WALL_THICKNESS)

        # Yggdrasil (arbre-monde)
        room.add_object(InteractiveObject(
            SCREEN_WIDTH // 2 - 80, int(SCREEN_HEIGHT * 0.22), 160, 160,
            "puzzle_activator", "Yggdrasil", "nordic"
        ))

        # Artefact nordique (clé)
        room.add_object(InteractiveObject(320, 550, 50, 50, "item", "Clé Nordique", "nordic"))

        # Porte de sortie
        room.add_door(Door(WALL_THICKNESS, SCREEN_HEIGHT // 2 - 40, 30, 80, "entrance", None))

        return room

    @staticmethod
    def create_roman_room() -> Room:
        """Crée la salle romaine."""
        room = Room("Forum Romain", "roman")

        # Murs extérieurs
        room.add_wall(0, 0, SCREEN_WIDTH, WALL_THICKNESS)
        room.add_wall(0, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(SCREEN_WIDTH - WALL_THICKNESS, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(0, SCREEN_HEIGHT - WALL_THICKNESS, SCREEN_WIDTH, WALL_THICKNESS)

        # Colonne impériale centrale
        room.add_object(InteractiveObject(
            SCREEN_WIDTH // 2 - 70, int(SCREEN_HEIGHT * 0.22), 140, 150,
            "puzzle_activator", "Colonne Impériale", "roman"
        ))

        # Artefact romain (clé)
        room.add_object(InteractiveObject(SCREEN_WIDTH - 250, 280, 50, 50, "item", "Clé Romaine", "roman"))

        # Colonnes décoratives
        room.add_object(InteractiveObject(200, 150, 60, 140, "pedestal", "Colonne de Marbre"))
        room.add_object(InteractiveObject(SCREEN_WIDTH - 260, 150, 60, 140, "pedestal", "Colonne de Marbre"))

        # Porte de sortie
        room.add_door(Door(SCREEN_WIDTH // 2 - 40, SCREEN_HEIGHT - WALL_THICKNESS - 30, 80, 30, "entrance", None))

        return room

    @staticmethod
    def create_chinese_room() -> Room:
        """Crée la salle chinoise."""
        room = Room("Temple du Dragon", "chinese")

        # Murs extérieurs
        room.add_wall(0, 0, SCREEN_WIDTH, WALL_THICKNESS)
        room.add_wall(0, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(SCREEN_WIDTH - WALL_THICKNESS, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(0, SCREEN_HEIGHT - WALL_THICKNESS, SCREEN_WIDTH, WALL_THICKNESS)

        # Autel du dragon central
        room.add_object(InteractiveObject(
            SCREEN_WIDTH // 2 - 75, int(SCREEN_HEIGHT * 0.21), 150, 140,
            "puzzle_activator", "Autel du Dragon", "chinese"
        ))

        # Artefact chinois (clé)
        room.add_object(InteractiveObject(300, 500, 50, 50, "item", "Clé Chinoise", "chinese"))

        # Statues de lions gardiens
        room.add_object(InteractiveObject(220, 220, 70, 80, "pedestal", "Lion Gardien"))
        room.add_object(InteractiveObject(SCREEN_WIDTH - 290, 220, 70, 80, "pedestal", "Lion Gardien"))

        # Porte de sortie
        room.add_door(Door(SCREEN_WIDTH // 2 - 40, WALL_THICKNESS, 80, 30, "entrance", None))

        return room

    @staticmethod
    def create_maya_room() -> Room:
        """Crée la salle maya."""
        room = Room("Pyramide de Kukulkan", "maya")

        # Murs extérieurs
        room.add_wall(0, 0, SCREEN_WIDTH, WALL_THICKNESS)
        room.add_wall(0, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(SCREEN_WIDTH - WALL_THICKNESS, 0, WALL_THICKNESS, SCREEN_HEIGHT)
        room.add_wall(0, SCREEN_HEIGHT - WALL_THICKNESS, SCREEN_WIDTH, WALL_THICKNESS)

        # Autel de Kukulkan central
        room.add_object(InteractiveObject(
            SCREEN_WIDTH // 2 - 80, int(SCREEN_HEIGHT * 0.20), 160, 150,
            "puzzle_activator", "Autel de Kukulkan", "maya"
        ))

        # Artefact maya (clé)
        room.add_object(InteractiveObject(SCREEN_WIDTH - 320, 480, 50, 50, "item", "Clé Maya", "maya"))

        # Totems décoratifs
        room.add_object(InteractiveObject(250, 180, 55, 120, "pedestal", "Totem Jaguar"))
        room.add_object(InteractiveObject(SCREEN_WIDTH - 305, 180, 55, 120, "pedestal", "Totem Serpent"))

        # Porte de sortie
        room.add_door(Door(WALL_THICKNESS, SCREEN_HEIGHT // 2 - 40, 30, 80, "entrance", None))

        return room
