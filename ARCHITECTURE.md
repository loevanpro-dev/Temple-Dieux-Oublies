# 🏗️ Architecture du Projet

## Structure Modulaire

Le projet a été complètement réorganisé en une architecture modulaire propre et maintenable.

```
Eval_python/
├── main.py                 # Point d'entrée (20 lignes)
├── src/                    # Package principal
│   ├── __init__.py        # Initialisation du package
│   ├── constants.py       # Constantes et configuration
│   ├── graphics.py        # Moteur de rendu graphique
│   ├── entities.py        # Entités (Player, Item, Door, etc.)
│   ├── rooms.py           # Gestion des salles
│   ├── puzzles.py         # Système d'énigmes
│   └── game.py            # Boucle principale du jeu
├── requirements.txt       # Dépendances
└── Documentation...
```

---

## 📦 Description des Modules

### 1. `main.py` (20 lignes)
**Rôle** : Point d'entrée ultra-simple du jeu.

```python
import pygame
from src.game import Game

def main():
    pygame.init()
    game = Game()
    game.run()
```

**Avantages** :
- Code minimal et clair
- Séparation des responsabilités
- Facile à comprendre

---

### 2. `src/constants.py` (60 lignes)
**Rôle** : Centralise toutes les constantes du jeu.

**Contenu** :
- Dimensions de l'écran (1200x800)
- FPS (60)
- Palette de couleurs thématiques
- Paramètres du joueur (taille, vitesse)
- Distances d'interaction

**Avantages** :
- Modification centralisée
- Pas de "magic numbers"
- Configuration simple

---

### 3. `src/graphics.py` (320 lignes)
**Rôle** : Moteur de rendu graphique avec effets visuels.

**Classe principale** : `GraphicsEngine` (static methods)

**Fonctionnalités** :
- ✨ **Dégradés de couleurs** : `draw_gradient_rect()`
- 🏛️ **Textures réalistes** : `draw_stone_texture()`, `draw_wood_texture()`
- 🚪 **Portes ornées** : `draw_ornate_door()` avec cadenas visuel
- ✨ **Objets brillants** : `draw_glowing_item()` avec effet de pulsation
- ⛩️ **Autels thématiques** : `draw_ornate_altar()` (grec/égyptien/nordique)
- 🎨 **Fonds thématiques** : `draw_themed_background()` avec motifs
- 🧑 **Personnage détaillé** : `draw_player_with_shadow()` avec ombre
- 🎯 **Boutons stylisés** : `draw_fancy_button()` avec états
- 📋 **Panneaux UI** : `draw_ui_panel()` avec bordures dorées

**Exemple d'amélioration** :
```python
# Avant (rectangles basiques)
pygame.draw.rect(screen, RED, door_rect)

# Après (porte ornée avec dégradé et décorations)
GraphicsEngine.draw_ornate_door(screen, door_rect, locked=True)
```

**Résultat** : Graphismes beaucoup plus riches et immersifs !

---

### 4. `src/entities.py` (130 lignes)
**Rôle** : Définit toutes les entités du jeu.

**Classes** :

#### `Direction(Enum)`
- UP, DOWN, LEFT, RIGHT

#### `Item(@dataclass)`
- Représente un objet collectable
- Propriétés : name, description, item_type
- Méthodes : `__eq__`, `__hash__` pour comparaisons

#### `Player`
- Gestion du joueur
- Propriétés : position, vitesse, inventaire, direction
- Méthodes :
  - `move()` : Déplacement avec collision
  - `add_item()`, `has_item()`, `remove_item()`
  - `draw()` : Rendu graphique amélioré

#### `InteractiveObject`
- Objets avec lesquels on peut interagir
- Types : "item", "puzzle_activator", "pedestal"
- Thèmes : neutral, greek, egyptian, nordic
- `draw()` : Rendu selon le type et le thème

#### `Door`
- Portes reliant les salles
- Propriétés : position, target_room, required_key, is_locked
- Méthodes : `unlock()`, `draw()`

---

### 5. `src/rooms.py` (185 lignes)
**Rôle** : Gestion des salles et de leur contenu.

**Classe principale** : `Room`

**Propriétés** :
- name, theme (entrance/greek/egyptian/nordic)
- walls, objects, doors, puzzle
- visited (pour le tracking)

**Méthodes** :
- `add_wall()`, `add_object()`, `add_door()`
- `set_puzzle()`
- `is_colliding()` : Détection de collision
- `get_nearby_object()`, `get_nearby_door()` : Interaction
- `draw()` : Rendu de la salle avec fond thématique

**Classe factory** : `RoomFactory`

**Méthodes statiques** :
- `create_entrance()` : Salle d'entrée avec 3 portes
- `create_greek_room()` : Sanctuaire d'Olympe
- `create_egyptian_room()` : Tombeau des Pharaons
- `create_nordic_room()` : Sanctuaire d'Asgard

**Avantages** :
- Séparation création/logique
- Facile d'ajouter de nouvelles salles
- Code modulaire et réutilisable

---

### 6. `src/puzzles.py` (340 lignes)
**Rôle** : Système d'énigmes avec interfaces graphiques.

**Classe de base** : `Puzzle`

**Propriétés** :
- name, description, theme
- is_solved, is_active

**Méthodes abstraites** :
- `activate()`, `deactivate()`, `solve()`
- `check_solution(answer)` : Validation
- `draw(screen)` : Interface graphique
- `handle_event(event)` : Gestion des clics

**Énigmes implémentées** :

#### 1. `GreekPuzzle`
**Concept** : Placer les trois frères olympiens dans l'ordre
- Interface : Boutons de sélection séquentielle
- Solution : Zeus → Poséidon → Hadès
- Graphisme : Thème bleu avec or

#### 2. `EgyptianPuzzle`
**Concept** : Code de 3 hiéroglyphes
- Interface : 4 symboles cliquables
- Solution : ☥ (Ankh) → 𓁹 (Œil) → 𓆣 (Scarabée)
- Graphisme : Thème sable avec hiéroglyphes géants

#### 3. `NordicPuzzle`
**Concept** : Sélectionner 3 royaumes parmi 6
- Interface : Grille de boutons toggle
- Solution : Asgard + Midgard + Jotunheim
- Graphisme : Thème glace avec runes

**Améliorations graphiques** :
- Boutons stylisés avec dégradés
- États visuels (sélectionné/non sélectionné)
- Panneaux semi-transparents
- Indices colorés
- Compteurs et feedback

---

### 7. `src/game.py` (285 lignes)
**Rôle** : Boucle principale et gestion globale du jeu.

**Classe principale** : `Game`

**Propriétés** :
- screen, clock, running
- player, rooms, current_room_name
- message, message_timer
- game_completed, frame_count

**Méthodes principales** :

#### Initialisation
- `__init__()` : Setup initial
- `setup_rooms()` : Création de toutes les salles

#### Navigation
- `get_current_room()` : Salle actuelle
- `change_room()` : Transition entre salles

#### Interactions
- `handle_interaction()` : Interaction E
- `handle_puzzle_result()` : Gestion des énigmes

#### Sauvegarde
- `save_game()` : Export JSON
- `load_game()` : Import JSON

#### Interface
- `show_message()` : Messages temporaires
- `draw_ui()` : HUD complet
- `check_game_completion()` : Victoire

#### Boucle principale
- `handle_events()` : Événements clavier/souris
- `handle_player_movement()` : Déplacement
- `run()` : Game loop (60 FPS)

**Architecture de la boucle** :
```python
while running:
    # 1. Événements
    handle_events()

    # 2. Logique
    handle_player_movement()
    check_game_completion()

    # 3. Rendu
    room.draw()
    player.draw()
    draw_ui()

    # 4. Rafraîchissement
    pygame.display.flip()
    clock.tick(60)
```

---

## 🎨 Améliorations Graphiques

### Avant (main_old.py)
- Rectangles de couleur unie
- Pas de textures
- Portes basiques (rouge/vert)
- Objets simples (cercles)
- Pas d'ombres ni d'effets
- Interface minimaliste

### Après (architecture modulaire)
- ✨ Dégradés de couleurs
- 🏛️ Textures de pierre réalistes
- 🚪 Portes ornées avec cadenas dorés
- 💎 Objets brillants avec halo pulsant
- ⛩️ Autels thématiques détaillés
- 👤 Personnage avec chapeau et sac à dos
- 🌅 Fonds thématiques (colonnes, hiéroglyphes, runes)
- 🎯 Boutons stylisés avec états visuels
- 📋 Panneaux UI élégants
- ✨ Ombres et effets de profondeur

**Résultat** : Le jeu ne ressemble plus à un escape game basique mais à un jeu d'aventure immersif dans un temple antique !

---

## 📊 Comparaison de Taille

| Fichier | Avant | Après | Réduction |
|---------|-------|-------|-----------|
| main.py | 869 lignes | 20 lignes | **-98%** |
| Total code | 869 lignes | ~1300 lignes | +50% fonctionnalités |

**Modules créés** :
- constants.py : 60 lignes
- graphics.py : 320 lignes (nouveau)
- entities.py : 130 lignes
- rooms.py : 185 lignes
- puzzles.py : 340 lignes
- game.py : 285 lignes
- **Total** : ~1320 lignes (mieux organisées + graphismes améliorés)

---

## 🎯 Avantages de la Nouvelle Architecture

### 1. Lisibilité
- Chaque module a une responsabilité claire
- Noms de fichiers explicites
- Code facile à naviguer

### 2. Maintenabilité
- Modification d'un aspect = un seul fichier
- Pas de dépendances circulaires
- Tests unitaires facilités

### 3. Extensibilité
- Ajouter une salle : modifier `rooms.py`
- Ajouter une énigme : hériter de `Puzzle`
- Ajouter un effet graphique : ajouter dans `GraphicsEngine`

### 4. Réutilisabilité
- `GraphicsEngine` peut être réutilisé dans d'autres projets
- Factory patterns pour création d'objets
- Méthodes statiques indépendantes

### 5. Présentation orale
- Architecture professionnelle
- Patterns de conception (Factory, Strategy)
- Code de qualité production

---

## 🚀 Pour Ajouter du Contenu

### Nouvelle salle
```python
# Dans src/rooms.py
@staticmethod
def create_chinese_room() -> Room:
    room = Room("Temple du Dragon", "chinese")
    # Ajouter murs, objets, portes...
    return room
```

### Nouvelle énigme
```python
# Dans src/puzzles.py
class ChinesePuzzle(Puzzle):
    def __init__(self):
        super().__init__("Le I-Ching", "...", "chinese")

    def draw(self, screen):
        # Interface graphique

    def check_solution(self, answer):
        # Logique de validation
```

### Nouvel effet graphique
```python
# Dans src/graphics.py
@staticmethod
def draw_water_effect(surface, rect):
    # Effet d'eau animée
```

---

## 📝 Résumé

**Ancien code** : 1 fichier monolithique de 869 lignes

**Nouveau code** : 7 modules spécialisés
- ✅ Plus lisible
- ✅ Plus maintenable
- ✅ Plus extensible
- ✅ Graphismes améliorés
- ✅ Architecture professionnelle

**Prêt pour** :
- Présentation orale avec explication d'architecture
- Note maximale en lisibilité et organisation
- Extensions futures faciles
