# 🎤 Notes pour la Présentation Orale

## 📋 Plan de Présentation (5-10 minutes)

### 1. Introduction (1 min)
"Bonjour, je vais vous présenter mon projet : **Le Temple des Dieux Oubliés**, un jeu d'aventure et d'énigmes développé en Python avec Pygame."

**Concept** :
- Jeu d'exploration vue top-down
- 3 salles thématiques (Grèce, Égypte, Scandinavie)
- 3 énigmes mythologiques à résoudre
- Système de progression avec clés et artefacts

---

### 2. Démonstration du Jeu (2-3 min)

**Lancer le jeu** : `python3 main.py`

**Parcours de démonstration** :
1. "Nous commençons dans la salle d'entrée avec 3 portes verrouillées"
2. "Je vais dans la salle grecque..." (montrer déplacement ZQSD)
3. "J'active l'énigme avec E..." (montrer l'interface)
4. "Je dois placer Zeus, Poséidon et Hadès dans le bon ordre" (résoudre)
5. "L'artefact apparaît, je le ramasse" (montrer l'inventaire)
6. "Je peux sauvegarder avec S" (montrer la sauvegarde)

**Points à montrer** :
- ✅ Déplacement fluide
- ✅ Interface des énigmes
- ✅ Système d'inventaire
- ✅ Messages d'information
- ✅ Sauvegarde/Chargement

---

### 3. Architecture du Code (3-4 min)

#### Structure Orientée Objet

**Classes principales** :
```python
Game           # Boucle principale et gestion globale
Player         # Personnage jouable
Room           # Salles du temple
Puzzle         # Classe de base pour les énigmes
  ├─ GreekPuzzle
  ├─ EgyptianPuzzle
  └─ NordicPuzzle
Door           # Portes verrouillées/déverrouillées
InteractiveObject  # Objets avec lesquels interagir
Item           # Objets collectables
```

**Pourquoi cette organisation ?**
- Séparation des responsabilités
- Code réutilisable (facile d'ajouter une nouvelle salle/énigme)
- Facilite la maintenance et la lecture

#### Systèmes Clés

**1. Détection de Collisions**
```python
def is_colliding(self, x, y, width, height) -> bool:
    player_rect = pygame.Rect(x, y, width, height)
    for wall in self.walls:
        if player_rect.colliderect(wall):
            return True
```
→ Utilisation de `pygame.Rect` pour des calculs optimisés

**2. Gestion d'État des Énigmes**
```python
class Puzzle:
    is_active = False   # Énigme affichée ou non
    is_solved = False   # Énigme résolue ou non
```
→ Pattern d'état simple et efficace

**3. Sauvegarde JSON**
```python
save_data = {
    "player_x": self.player.x,
    "player_y": self.player.y,
    "inventory": [...],
    "rooms": {...}
}
json.dump(save_data, f)
```
→ Format lisible et facile à déboguer

**4. Boucle de Jeu Principale**
```python
while running:
    # 1. Gérer les événements (clavier, souris)
    for event in pygame.event.get():
        handle_event(event)

    # 2. Mettre à jour la logique
    player.move(dx, dy, room)

    # 3. Afficher
    room.draw(screen)
    player.draw(screen)

    # 4. Rafraîchir (60 FPS)
    pygame.display.flip()
    clock.tick(60)
```
→ Pattern classique de game loop

---

### 4. Défis Techniques Surmontés (2 min)

#### Défi 1 : Transitions entre Salles
**Problème** : Comment positionner le joueur correctement après avoir changé de salle ?

**Solution** :
```python
def change_room(self, room_name, door_direction):
    if door_direction == "up":
        self.player.y = SCREEN_HEIGHT - 150
    elif door_direction == "down":
        self.player.y = 100
```
→ Détection de la direction de la porte et repositionnement intelligent

#### Défi 2 : Synchronisation Énigme ↔ Artefact
**Problème** : L'artefact ne doit apparaître que quand l'énigme est résolue

**Solution** :
```python
def handle_puzzle_result(self, result):
    if result:
        room.puzzle.solve()
        for obj in room.objects:
            if obj.obj_type == "item":
                obj.is_active = True  # Réactiver l'objet
```
→ Les objets existent dès le départ mais sont inactifs

#### Défi 3 : Interface Interactive des Énigmes
**Problème** : Créer des boutons cliquables sans bibliothèque UI

**Solution** :
```python
def handle_event(self, event):
    if event.type == pygame.MOUSEBUTTONDOWN:
        for button_rect, value in self.buttons:
            if button_rect.collidepoint(event.pos):
                # Action du bouton
```
→ Stockage des rectangles et détection de collision avec la souris

#### Défi 4 : Sauvegarde Complète de l'État
**Problème** : Sauvegarder tous les aspects du jeu

**Solution** : Parcourir toutes les salles et objets pour créer un snapshot JSON complet
→ Restauration fidèle lors du chargement

---

### 5. Fonctionnalités Implémentées (1 min)

✅ **Vue top-down** avec déplacement fluide
✅ **Détection de collisions** avec murs et objets
✅ **3 énigmes complètes** avec interfaces différentes
✅ **Système d'inventaire** avec affichage UI
✅ **Portes verrouillées** avec système de clés
✅ **Sauvegarde/Chargement** en JSON
✅ **Messages contextuels** pour guider le joueur
✅ **Écran de victoire** à la fin
✅ **Code structuré** avec 11 classes
✅ **869 lignes** de Python pur

---

## 💡 Améliorations Possibles (si on vous pose la question)

### Court terme
- Ajouter des sons et de la musique (avec pygame.mixer)
- Créer des sprites graphiques au lieu de formes géométriques
- Ajouter des animations de déplacement

### Moyen terme
- Plus de salles et d'énigmes (Rome, Inde, etc.)
- Système de hints progressifs si le joueur est bloqué
- Chronomètre et score

### Long terme
- Mode multijoueur local
- Éditeur de niveaux
- Dialogues avec des PNJ

---

## 🎯 Points Forts à Mettre en Avant

1. **Code propre et structuré** : Utilisation intensive de classes et POO
2. **Jeu complet et fonctionnel** : Toutes les fonctionnalités annoncées sont implémentées
3. **Pas de TODO ni de pseudo-code** : Code production-ready
4. **Sauvegarde persistante** : Le joueur peut reprendre sa partie
5. **Thème original** : Mythologies croisées avec énigmes culturelles
6. **Jouable immédiatement** : Une simple commande pour lancer

---

## ❓ Questions Probables et Réponses

### "Pourquoi Pygame ?"
"Pygame est une bibliothèque Python mature et bien documentée, parfaite pour créer des jeux 2D. Elle offre des primitives de dessin, de gestion d'événements et de collision sans être trop complexe."

### "Comment avez-vous conçu les énigmes ?"
"J'ai voulu des énigmes basées sur la culture mythologique, avec des difficultés croissantes. La première est simple (ordre), la deuxième nécessite de comprendre des symboles, et la troisième demande de connaître la mythologie nordique."

### "Pourquoi JSON pour la sauvegarde ?"
"JSON est lisible par l'humain, facile à déboguer, et natif en Python. C'est parfait pour un format de sauvegarde simple mais extensible."

### "Comment gérez-vous les collisions ?"
"J'utilise pygame.Rect qui offre des méthodes optimisées comme colliderect(). Chaque objet solide a un rectangle, et je teste les collisions avant de valider un déplacement."

### "Le code est-il extensible ?"
"Oui, grâce à l'héritage. Par exemple, pour ajouter une énigme, je crée une nouvelle classe héritant de Puzzle et j'implémente check_solution() et draw(). Les énigmes sont totalement indépendantes."

### "Combien de temps avez-vous mis ?"
"Le projet représente [X heures] de travail, incluant la conception, le développement, et les tests."

---

## 📊 Métriques du Projet

- **Lignes de code** : 869 lignes
- **Classes** : 11 classes
- **Fonctions/Méthodes** : ~40 méthodes
- **Énigmes** : 3 énigmes complètes
- **Salles** : 4 salles
- **Taux de commentaires** : Code auto-documenté avec docstrings
- **Dépendances** : 1 seule (Pygame)

---

## 🎬 Conclusion (30 sec)

"En conclusion, ce projet m'a permis de mettre en pratique la programmation orientée objet, la gestion d'événements, et la persistance de données. Le jeu est complet, jouable, et extensible. Je suis prêt à répondre à vos questions."

---

## ⚠️ Avant la Présentation

### Checklist technique
- [ ] Pygame installé (`pip install pygame`)
- [ ] Jeu testé et fonctionnel
- [ ] Sauvegarde testée (S puis L)
- [ ] Toutes les énigmes résolues au moins une fois
- [ ] Code source ouvert dans un éditeur
- [ ] Terminal prêt avec le bon dossier

### Checklist personnelle
- [ ] Connaître les solutions des énigmes par cœur
- [ ] Pouvoir expliquer chaque classe
- [ ] Être capable de naviguer dans le code rapidement
- [ ] Avoir préparé des réponses aux questions probables

---

Bonne présentation ! 🚀
