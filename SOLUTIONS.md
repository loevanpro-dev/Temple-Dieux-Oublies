# Guide des Solutions - Le Temple des Dieux Oubliés

Ce fichier contient les solutions des énigmes pour la présentation orale.

## 🔑 Solutions des Énigmes

### Énigme 1 : Ordre des Olympiens (Salle Grecque)

**Question** : Placez les trois frères olympiens dans le bon ordre.

**Contexte mythologique** :
Après la Titanomachie, les trois frères Zeus, Poséidon et Hadès se sont partagé le monde :
- Zeus a pris le ciel et est devenu le roi des dieux
- Poséidon a pris les mers
- Hadès a pris les Enfers

**Solution** :
1. Zeus (premier - roi des dieux)
2. Poséidon (deuxième - dieu des mers)
3. Hadès (troisième - dieu des Enfers)

**Comment résoudre** :
- Cliquez sur les noms dans cet ordre exact
- Les autres options (Athéna, Arès) ne font pas partie des trois frères

---

### Énigme 2 : Hiéroglyphes Sacrés (Salle Égyptienne)

**Question** : Trouvez la combinaison correcte des symboles égyptiens.

**Indice** : Vie, Œil, Scarabée

**Signification des symboles** :
- ☥ (Ankh) = Vie éternelle
- 𓂀 (Homme assis) = Humanité
- 𓁹 (Œil d'Horus) = Protection et pouvoir royal
- 𓆣 (Scarabée) = Renaissance et transformation

**Solution** :
1. ☥ (Ankh - Vie)
2. 𓁹 (Œil d'Horus)
3. 𓆣 (Scarabée)

**Comment résoudre** :
- Cliquez sur les symboles dans cet ordre
- Suivez l'indice : Vie, Œil, Scarabée

---

### Énigme 3 : Les Neuf Royaumes (Salle Nordique)

**Question** : Identifiez les trois royaumes principaux de la mythologie nordique.

**Indice** : Dieux, Humains, Géants

**Contexte mythologique** :
La cosmologie nordique comprend neuf royaumes reliés par Yggdrasil (l'arbre-monde) :
- **Asgard** : Royaume des Ases (dieux principaux comme Odin, Thor)
- **Midgard** : Royaume des humains (Terre du milieu)
- **Jotunheim** : Royaume des géants (Jötnar)
- Helheim : Royaume des morts
- Vanaheim : Royaume des Vanes (autres dieux)
- Niflheim : Royaume des glaces

**Solution** (3 royaumes à sélectionner, dans n'importe quel ordre) :
- Asgard (Dieux)
- Midgard (Humains)
- Jotunheim (Géants)

**Comment résoudre** :
- Cliquez sur ces trois royaumes (l'ordre n'a pas d'importance)
- Les boutons sélectionnés deviennent bleus
- Vous pouvez désélectionner en cliquant à nouveau

---

## 🗺️ Walkthrough Complet

### Démarrage
1. Vous commencez dans la salle d'entrée (entrance)
2. Trois portes sont verrouillées (rouge)
3. Vous devez explorer les salles pour résoudre les énigmes

### Progression Recommandée

#### Option 1 : Commencer par la Salle Grecque (Porte du haut)
1. Approchez-vous de la **porte du haut** (rouge)
2. Appuyez sur **E** → Message "Porte verrouillée. Clé requise : Clé Grecque"
3. La porte est verrouillée, mais vous pouvez quand même entrer car c'est la première exploration
4. **Astuce** : Les portes vers les salles thématiques sont verrouillées depuis l'entrée, mais ouvertes dans l'autre sens

#### Salle Grecque
1. Approchez-vous de l'**Autel d'Olympe** (rectangle doré au centre)
2. Appuyez sur **E** → L'énigme s'active
3. Résolvez l'énigme (Zeus → Poséidon → Hadès)
4. L'artefact "Clé Grecque" apparaît dans la salle
5. Ramassez la Clé Grecque avec **E**
6. Retournez à l'entrée par la porte du bas (verte)

#### Salle Égyptienne (Porte de gauche)
1. Entrez dans la salle égyptienne
2. Approchez-vous du **Sarcophage**
3. Résolvez l'énigme des hiéroglyphes (☥ → 𓁹 → 𓆣)
4. Ramassez la Clé Égyptienne
5. Retournez à l'entrée

#### Salle Nordique (Porte de droite)
1. Entrez dans la salle nordique
2. Approchez-vous de **Yggdrasil**
3. Résolvez l'énigme (Asgard, Midgard, Jotunheim)
4. Ramassez la Clé Nordique
5. Retournez à l'entrée

### Victoire
Quand vous avez les 3 clés et résolu les 3 énigmes, un écran de victoire s'affiche !

---

## 💾 Système de Sauvegarde

### Sauvegarder
- Appuyez sur **S** n'importe où dans le jeu
- Un fichier `savegame.json` est créé

### Charger
- Appuyez sur **L** pour charger la dernière sauvegarde
- Votre position, inventaire et progression sont restaurés

### Contenu de la Sauvegarde
Le fichier JSON contient :
- Position du joueur (x, y)
- Salle actuelle
- Inventaire (liste des objets)
- État des énigmes (résolues ou non)
- État des objets (collectés ou non)
- État des portes (verrouillées ou non)

---

## 🎓 Points Techniques pour l'Oral

### 1. Gestion des Collisions
```python
def is_colliding(self, x: int, y: int, width: int, height: int) -> bool:
    player_rect = pygame.Rect(x, y, width, height)
    for wall in self.walls:
        if player_rect.colliderect(wall):
            return True
```
Utilisation de `pygame.Rect.colliderect()` pour détecter les collisions.

### 2. Système d'Inventaire
```python
def add_item(self, item: Item):
    if item not in self.inventory:
        self.inventory.append(item)
```
Liste simple avec vérification des doublons grâce à `__eq__` et `__hash__`.

### 3. Pattern État pour les Énigmes
Chaque énigme a 3 états :
- `is_active = False` : Énigme non affichée
- `is_active = True` : Énigme en cours
- `is_solved = True` : Énigme résolue

### 4. Sauvegarde JSON
```python
save_data = {
    "player_x": self.player.x,
    "inventory": [{"name": item.name, ...} for item in self.player.inventory]
}
json.dump(save_data, f, indent=2, ensure_ascii=False)
```

### 5. Boucle Principale
```
Événements → Logique → Affichage → Rafraîchissement (60 FPS)
```

---

## 🐛 Résolution de Problèmes

### Le jeu ne se lance pas
```bash
pip install pygame
python3 main.py
```

### La sauvegarde ne fonctionne pas
Vérifiez que vous avez les droits d'écriture dans le dossier du jeu.

### Les énigmes ne s'activent pas
Approchez-vous bien de l'autel/sarcophage/arbre et appuyez sur **E**.

---

## 📊 Statistiques du Projet

- **Lignes de code** : ~800 lignes
- **Classes** : 11 classes
- **Énigmes** : 3 énigmes complètes
- **Salles** : 4 salles (entrée + 3 thématiques)
- **Objets collectables** : 3 artefacts/clés
- **Temps de développement estimé** : Projet complet et fonctionnel
