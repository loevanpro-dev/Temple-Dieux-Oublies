# Le Temple des Dieux Oubliés

Jeu d'aventure et d'énigmes développé en Python avec Pygame pour un projet scolaire.

## 📖 Concept

Vous incarnez un archéologue explorant un temple antique divisé en plusieurs salles thématiques :
- **Salle Grecque** : Mythologie olympienne
- **Salle Égyptienne** : Hiéroglyphes et symboles sacrés
- **Salle Nordique** : Les neuf royaumes

Chaque salle contient une énigme à résoudre pour débloquer un artefact et progresser dans le temple.

## 🎮 Commandes

- **ZQSD** ou **Flèches directionnelles** : Déplacer le personnage
- **E** : Interagir avec les objets (autels, portes, artefacts)
- **S** : Sauvegarder la partie
- **L** : Charger la partie
- **ESC** : Quitter le jeu

## 🧩 Les Énigmes

### 1. Ordre des Olympiens (Salle Grecque)
Placez les trois frères olympiens dans le bon ordre : Zeus, Poséidon, Hadès

### 2. Hiéroglyphes Sacrés (Salle Égyptienne)
Trouvez la combinaison correcte des symboles égyptiens.
Indice : Vie (☥), Œil (𓁹), Scarabée (𓆣)

### 3. Les Neuf Royaumes (Salle Nordique)
Identifiez les trois royaumes principaux de la mythologie nordique.
Indice : Dieux, Humains, Géants = Asgard, Midgard, Jotunheim

## 🎯 Objectif

Résoudre les trois énigmes et collecter tous les artefacts pour compléter l'exploration du temple.

## 🚀 Lancement

```bash
python3 main.py
```

## 📋 Prérequis

- Python 3.x
- Pygame

Installation de Pygame :
```bash
pip install pygame
```

## 💾 Sauvegarde

Le jeu sauvegarde automatiquement :
- Position du joueur
- Inventaire
- Énigmes résolues
- État des portes

Le fichier de sauvegarde `savegame.json` est créé dans le même dossier que le jeu.

## 🏗️ Structure du Code

Le projet utilise une **architecture modulaire** professionnelle :

```
Eval_python/
├── main.py              # Point d'entrée (20 lignes)
└── src/                 # Package principal
    ├── constants.py     # Configuration et constantes
    ├── graphics.py      # Moteur de rendu avec effets visuels
    ├── entities.py      # Player, Item, Door, InteractiveObject
    ├── rooms.py         # Room, RoomFactory
    ├── puzzles.py       # Puzzle, GreekPuzzle, EgyptianPuzzle, NordicPuzzle
    └── game.py          # Boucle principale et gestion globale
```

**Avantages** :
- Code organisé et maintenable
- Séparation des responsabilités
- Facile à étendre et modifier
- Graphismes améliorés avec textures et effets

Voir [ARCHITECTURE.md](ARCHITECTURE.md) pour les détails complets.

## 🎨 Fonctionnalités

### Gameplay
- ✅ Vue top-down immersive
- ✅ Déplacement fluide avec détection de collisions
- ✅ Système d'inventaire
- ✅ 3 énigmes complètes et différentes
- ✅ Système de portes verrouillées/clés
- ✅ Sauvegarde/Chargement
- ✅ Écran de victoire

### Graphismes Améliorés
- ✨ Dégradés de couleurs et textures de pierre
- 🚪 Portes ornées avec cadenas dorés
- 💎 Objets brillants avec effet de pulsation
- ⛩️ Autels thématiques détaillés (grec/égyptien/nordique)
- 👤 Personnage avec chapeau d'explorateur et sac à dos
- 🌅 Fonds thématiques (colonnes, hiéroglyphes, runes)
- 🎯 Boutons stylisés avec états visuels
- 📋 Interface UI élégante avec panneaux dorés
- ✨ Ombres et effets de profondeur

## 📝 Notes pour la présentation orale

### Points clés à expliquer :

1. **Architecture orientée objet** : Chaque élément du jeu est une classe
2. **Système de collision** : Utilisation de pygame.Rect pour détecter les collisions
3. **Gestion d'état** : Les énigmes ont des états (active/inactive/résolue)
4. **Persistance** : Sauvegarde en JSON pour stocker l'état du jeu
5. **Boucle de jeu** : Pattern classique (événements → logique → affichage)

### Difficultés surmontées :

- Gestion des transitions entre salles
- Synchronisation entre résolution d'énigme et apparition d'artefact
- Interface des énigmes avec boutons cliquables
- Système de sauvegarde complet

### Améliorations possibles :

- Ajouter des animations de déplacement
- Plus de salles et d'énigmes
- Musique et effets sonores
- Sprites bitmap avec spritesheets
- Système de hints progressifs
- Mode multijoueur local

## 📚 Documentation

- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Explication détaillée de l'architecture modulaire
- **[QUICKSTART.md](QUICKSTART.md)** - Guide de démarrage rapide
- **[SOLUTIONS.md](SOLUTIONS.md)** - Solutions des énigmes et walkthrough
- **[NOTES_ORAL.md](NOTES_ORAL.md)** - Plan de présentation orale
