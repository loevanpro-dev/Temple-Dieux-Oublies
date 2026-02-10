"""
Module principal de gestion du jeu.
"""

import pygame
import json
import sys
from typing import Dict
from src.constants import *
from src.entities import Player, Item
from src.rooms import Room, RoomFactory
from src.puzzles import GreekPuzzle, EgyptianPuzzle, NordicPuzzle, RomanPuzzle, ChinesePuzzle, MayaPuzzle
from src.graphics import GraphicsEngine
from src.narration import (
    get_room_entry_message, get_puzzle_activation_message,
    get_success_message, get_failure_message, format_objectives_status
)


class Game:
    """Classe principale du jeu."""

    def __init__(self):
        # Mode plein écran
        if FULLSCREEN:
            self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
        else:
            self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Le Temple des Dieux Oubliés")
        self.clock = pygame.time.Clock()
        self.running = True

        self.player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.rooms: Dict[str, Room] = {}
        self.current_room_name = "entrance"

        self.message = ""
        self.message_timer = 0
        self.message_duration = 120

        self.game_completed = False
        self.frame_count = 0

        self.setup_rooms()

    def setup_rooms(self):
        """Initialise toutes les salles du jeu."""
        # Création des salles
        self.rooms["entrance"] = RoomFactory.create_entrance()
        self.rooms["greek"] = RoomFactory.create_greek_room()
        self.rooms["egyptian"] = RoomFactory.create_egyptian_room()
        self.rooms["nordic"] = RoomFactory.create_nordic_room()
        self.rooms["roman"] = RoomFactory.create_roman_room()
        self.rooms["chinese"] = RoomFactory.create_chinese_room()
        self.rooms["maya"] = RoomFactory.create_maya_room()

        # Ajout des énigmes
        self.rooms["greek"].set_puzzle(GreekPuzzle())
        self.rooms["egyptian"].set_puzzle(EgyptianPuzzle())
        self.rooms["nordic"].set_puzzle(NordicPuzzle())
        self.rooms["roman"].set_puzzle(RomanPuzzle())
        self.rooms["chinese"].set_puzzle(ChinesePuzzle())
        self.rooms["maya"].set_puzzle(MayaPuzzle())

    def get_current_room(self) -> Room:
        """Retourne la salle actuelle."""
        return self.rooms[self.current_room_name]

    def change_room(self, room_name: str, door_direction: str = "down"):
        """Change de salle et repositionne le joueur."""
        self.current_room_name = room_name
        room = self.rooms[room_name]

        # Première visite : message d'ambiance
        if not room.visited:
            room.visited = True
            entry_message = get_room_entry_message(room.theme)
            self.show_message(entry_message)
        else:
            self.show_message(f"→ {room.name}")

        if door_direction == "up":
            self.player.y = SCREEN_HEIGHT - 150
        elif door_direction == "down":
            self.player.y = 100
        elif door_direction == "left":
            self.player.x = SCREEN_WIDTH - 150
        elif door_direction == "right":
            self.player.x = 100

    def show_message(self, text: str):
        """Affiche un message temporaire."""
        self.message = text
        self.message_timer = self.message_duration

    def handle_interaction(self):
        """Gère l'interaction du joueur avec l'environnement."""
        room = self.get_current_room()

        # Interaction avec les objets
        nearby_obj = room.get_nearby_object(self.player)
        if nearby_obj:
            if nearby_obj.obj_type == "item":
                item = Item(nearby_obj.name, f"Artefact de {room.name}", "key")
                if self.player.add_item(item):
                    nearby_obj.is_active = False
                    self.show_message(f"✓ {nearby_obj.name} obtenue !")

                    # Déverrouiller les portes correspondantes
                    for all_room in self.rooms.values():
                        for door in all_room.doors:
                            if door.required_key == nearby_obj.name:
                                door.unlock()
                return

            elif nearby_obj.obj_type == "puzzle_activator":
                if room.puzzle and not room.puzzle.is_solved:
                    room.puzzle.activate()
                    activation_msg = get_puzzle_activation_message(room.theme)
                    self.show_message(activation_msg)
                elif room.puzzle and room.puzzle.is_solved:
                    self.show_message("✓ Cette énigme a déjà été résolue.")
                return

        # Interaction avec les portes
        nearby_door = room.get_nearby_door(self.player)
        if nearby_door:
            if nearby_door.is_locked:
                if nearby_door.required_key == "__COMPLETE_GAME__":
                    self.show_message("⚠️ Porte scellée - Résolvez toutes les énigmes et collectez toutes les clés")
                else:
                    self.show_message(f"🔒 Porte verrouillée - {nearby_door.required_key} requise")
            else:
                # Porte de sortie finale
                if nearby_door.target_room == "exit":
                    self.game_completed = True
                    self.show_message("🏆 FÉLICITATIONS ! Vous avez échappé du temple !")
                    return
                
                # Déterminer la direction de la porte
                if nearby_door.y < 100:
                    door_direction = "up"
                elif nearby_door.y > SCREEN_HEIGHT - 100:
                    door_direction = "down"
                elif nearby_door.x < 100:
                    door_direction = "left"
                else:
                    door_direction = "right"

                self.change_room(nearby_door.target_room, door_direction)
                self.show_message(f"→ {self.rooms[nearby_door.target_room].name}")

    def handle_puzzle_result(self, result: bool):
        """Gère le résultat d'une énigme."""
        room = self.get_current_room()
        if result:
            room.puzzle.solve()
            success_msg = get_success_message(room.theme)
            self.show_message(success_msg)

            # Activer l'artefact de la salle
            for obj in room.objects:
                if obj.obj_type == "item":
                    obj.is_active = True
        else:
            failure_msg = get_failure_message(room.theme)
            self.show_message(failure_msg)

    def check_game_completion(self):
        """Vérifie si le jeu est complété."""
        if not self.game_completed:
            all_puzzles_solved = all(
                room.puzzle.is_solved
                for room in self.rooms.values()
                if room.puzzle
            )
            all_keys_collected = all(
                self.player.has_item(key)
                for key in ["Clé Grecque", "Clé Égyptienne", "Clé Nordique", "Clé Romaine", "Clé Chinoise", "Clé Maya"]
            )

            if all_puzzles_solved and all_keys_collected:
                # Déverrouiller la porte de sortie finale
                entrance = self.rooms["entrance"]
                for door in entrance.doors:
                    if door.target_room == "exit":
                        door.unlock()
                self.show_message("✨ La porte de sortie finale est apparue au centre du temple !")

    def save_game(self):
        """Sauvegarde l'état du jeu."""
        save_data = {
            "player_x": self.player.x,
            "player_y": self.player.y,
            "current_room": self.current_room_name,
            "inventory": [
                {"name": item.name, "description": item.description, "type": item.item_type}
                for item in self.player.inventory
            ],
            "rooms": {}
        }

        for room_name, room in self.rooms.items():
            room_data = {
                "visited": room.visited,
                "puzzle_solved": room.puzzle.is_solved if room.puzzle else False,
                "objects": [
                    {"name": obj.name, "active": obj.is_active}
                    for obj in room.objects if obj.obj_type == "item"
                ],
                "doors": [{"locked": door.is_locked} for door in room.doors]
            }
            save_data["rooms"][room_name] = room_data

        with open("savegame.json", "w", encoding="utf-8") as f:
            json.dump(save_data, f, indent=2, ensure_ascii=False)

        self.show_message("💾 Partie sauvegardée !")

    def load_game(self):
        """Charge une partie sauvegardée."""
        try:
            with open("savegame.json", "r", encoding="utf-8") as f:
                save_data = json.load(f)

            self.player.x = save_data["player_x"]
            self.player.y = save_data["player_y"]
            self.current_room_name = save_data["current_room"]

            self.player.inventory = [
                Item(item["name"], item["description"], item["type"])
                for item in save_data["inventory"]
            ]

            for room_name, room_data in save_data["rooms"].items():
                room = self.rooms[room_name]
                room.visited = room_data["visited"]

                if room.puzzle:
                    if room_data["puzzle_solved"]:
                        room.puzzle.solve()

                for obj_data in room_data["objects"]:
                    for obj in room.objects:
                        if obj.obj_type == "item" and obj.name == obj_data["name"]:
                            obj.is_active = obj_data["active"]

                for i, door_data in enumerate(room_data["doors"]):
                    if i < len(room.doors):
                        room.doors[i].is_locked = door_data["locked"]

            self.show_message("📂 Partie chargée !")
            return True
        except FileNotFoundError:
            self.show_message("⚠ Aucune sauvegarde trouvée")
            return False

    def draw_ui(self):
        """Dessine l'interface utilisateur."""
        # Inventaire
        inventory_items = [item.name for item in self.player.inventory]
        inventory_text = "Inventaire : " + ", ".join(inventory_items) if inventory_items else "Inventaire : Vide"

        margin_top = max(20, int(SCREEN_HEIGHT * 0.025))
        margin_left = max(20, int(SCREEN_WIDTH * 0.015))
        
        # Inventaire (en haut à gauche)
        inv_width = min(600, int(SCREEN_WIDTH * 0.35))
        inv_panel = pygame.Rect(margin_left, margin_top, inv_width, 55)
        GraphicsEngine.draw_ui_panel(self.screen, inv_panel, "", [inventory_text])
        
        # Bannière de salle (petite, en bas à droite)
        room = self.get_current_room()
        room_banner_width = min(350, int(SCREEN_WIDTH * 0.22))
        room_banner_height = max(50, int(SCREEN_HEIGHT * 0.055))
        margin_bottom = max(15, int(SCREEN_HEIGHT * 0.015))
        margin_right = max(20, int(SCREEN_WIDTH * 0.015))
        room_banner_y = SCREEN_HEIGHT - room_banner_height - margin_bottom
        room_banner_x = SCREEN_WIDTH - room_banner_width - margin_right
        room_banner = pygame.Rect(
            room_banner_x,
            room_banner_y,
            room_banner_width,
            room_banner_height
        )
        GraphicsEngine.draw_room_banner(self.screen, room_banner, room.name, room.theme)

        # Objectifs (panneau en bas à gauche)
        objectives_status = format_objectives_status(self)
        obj_height = max(140, int(SCREEN_HEIGHT * 0.15))
        obj_width = min(420, int(SCREEN_WIDTH * 0.25))
        obj_y = SCREEN_HEIGHT - obj_height - margin_bottom
        obj_panel = pygame.Rect(margin_left, obj_y, obj_width, obj_height)
        GraphicsEngine.draw_ui_panel(self.screen, obj_panel, "🎯 Objectifs", objectives_status)

        # Contrôles
        controls = ["ZQSD/↑↓←→ Déplacer", "E Interagir", "S Sauvegarder", "L Charger"]
        controls_y = max(20, int(SCREEN_HEIGHT * 0.025))
        control_spacing = max(32, int(SCREEN_HEIGHT * 0.035))
        margin_right = max(20, int(SCREEN_WIDTH * 0.015))
        for i, control in enumerate(controls):
            font = pygame.font.Font(None, 26)
            control_surface = font.render(control, True, WHITE)
            bg_rect = pygame.Rect(
                SCREEN_WIDTH - control_surface.get_width() - margin_right - 20,
                controls_y + i * control_spacing,
                control_surface.get_width() + 20,
                28
            )
            panel_surface = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
            panel_surface.fill((*BLACK, 180))
            self.screen.blit(panel_surface, bg_rect)
            pygame.draw.rect(self.screen, GOLD, bg_rect, 2)
            self.screen.blit(control_surface, (bg_rect.x + 10, bg_rect.y + 5))

        # Messages
        if self.message_timer > 0:
            font_msg = pygame.font.Font(None, 36)
            msg_surface = font_msg.render(self.message, True, WHITE)
            msg_height = max(65, int(SCREEN_HEIGHT * 0.07))
            msg_y = SCREEN_HEIGHT - max(100, int(SCREEN_HEIGHT * 0.11))
            msg_rect = pygame.Rect(
                SCREEN_WIDTH // 2 - msg_surface.get_width() // 2 - 30,
                msg_y,
                msg_surface.get_width() + 60,
                msg_height
            )
            GraphicsEngine.draw_ui_panel(self.screen, msg_rect)
            self.screen.blit(msg_surface, (msg_rect.x + 30, msg_rect.y + (msg_height - msg_surface.get_height()) // 2))
            self.message_timer -= 1

        # Écran de victoire
        if self.game_completed:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((*BLACK, 240))
            self.screen.blit(overlay, (0, 0))

            victory_panel = pygame.Rect(200, 200, SCREEN_WIDTH - 400, SCREEN_HEIGHT - 400)
            GraphicsEngine.draw_ui_panel(self.screen, victory_panel, "🏆 VICTOIRE ! 🏆")

            font_text = pygame.font.Font(None, 36)
            lines = [
                "",
                "Vous avez résolu toutes les énigmes",
                "et collecté tous les artefacts sacrés !",
                "",
                "Le Temple des Dieux Oubliés",
                "révèle ses secrets...",
                "",
                "Appuyez sur ESC pour quitter"
            ]

            y_offset = victory_panel.y + 80
            for line in lines:
                text_surface = font_text.render(line, True, GOLD if line.strip() else WHITE)
                text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
                self.screen.blit(text_surface, text_rect)
                y_offset += 45

    def handle_events(self):
        """Gère les événements du jeu."""
        room = self.get_current_room()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

                if event.key == pygame.K_e:
                    if not (room.puzzle and room.puzzle.is_active):
                        self.handle_interaction()

                if event.key == pygame.K_s:
                    if not (room.puzzle and room.puzzle.is_active):
                        self.save_game()

                if event.key == pygame.K_l:
                    if not (room.puzzle and room.puzzle.is_active):
                        self.load_game()

            # Événements des énigmes
            if room.puzzle and room.puzzle.is_active:
                result = room.puzzle.handle_event(event)
                if result is not None:
                    room.puzzle.deactivate()
                    self.handle_puzzle_result(result)

    def handle_player_movement(self):
        """Gère le déplacement du joueur."""
        room = self.get_current_room()

        if not (room.puzzle and room.puzzle.is_active):
            keys = pygame.key.get_pressed()
            dx = 0
            dy = 0

            if keys[pygame.K_LEFT] or keys[pygame.K_q]:
                dx = -self.player.speed
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                dx = self.player.speed
            if keys[pygame.K_UP] or keys[pygame.K_z]:
                dy = -self.player.speed
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                dy = self.player.speed

            if dx != 0 or dy != 0:
                self.player.move(dx, dy, room)

    def run(self):
        """Boucle principale du jeu."""
        while self.running:
            self.frame_count += 1

            # Événements
            self.handle_events()

            # Déplacement
            self.handle_player_movement()

            # Vérification de la victoire
            self.check_game_completion()

            # Rendu
            room = self.get_current_room()
            room.draw(self.screen, self.frame_count)
            self.player.draw(self.screen, self.frame_count)
            self.draw_ui()

            # Énigmes
            if room.puzzle and room.puzzle.is_active:
                room.puzzle.draw(self.screen)

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()
