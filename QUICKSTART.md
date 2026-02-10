# 🚀 Démarrage Rapide

## Installation et Lancement en 3 étapes

### 1. Installer Pygame
```bash
pip install pygame
```

Ou avec le fichier requirements.txt :
```bash
pip install -r requirements.txt
```

### 2. Lancer le jeu
```bash
python3 main.py
```

### 3. Jouer !
- **ZQSD** ou **Flèches** : Se déplacer
- **E** : Interagir
- **S** : Sauvegarder
- **L** : Charger

---

## 🎮 Premières Minutes de Jeu

### Vous êtes dans la salle d'entrée
Vous voyez 3 portes de couleur rouge (verrouillées).

### Premier objectif : Explorer une salle
1. Dirigez-vous vers la **porte du HAUT** (salle grecque)
2. Essayez d'interagir avec **E**
3. Notez que la porte nécessite une clé
4. Les salles sont accessibles pour une première exploration

### Dans la salle grecque (bleue)
1. Approchez-vous du **rectangle doré** au centre (Autel d'Olympe)
2. Appuyez sur **E** pour activer l'énigme
3. Une interface s'affiche avec des noms de dieux grecs
4. Cliquez sur : **Zeus**, puis **Poséidon**, puis **Hadès**
5. Cliquez sur **Valider**
6. L'énigme est résolue ! Un artefact apparaît dans la salle
7. Ramassez l'artefact (cercle doré) avec **E**
8. Regardez en haut à gauche : la "Clé Grecque" est dans votre inventaire !

### Retour à l'entrée
1. Dirigez-vous vers la **porte du BAS** (maintenant verte)
2. Appuyez sur **E** pour revenir à l'entrée

### Continuez l'exploration
Répétez le processus pour les deux autres salles :
- **Salle Égyptienne** (porte de gauche, couleur sable)
- **Salle Nordique** (porte de droite, couleur glace)

---

## 📝 Aide-Mémoire des Solutions

### Salle Grecque
**Ordre** : Zeus → Poséidon → Hadès

### Salle Égyptienne
**Symboles** : ☥ → 𓁹 → 𓆣

### Salle Nordique
**Royaumes** : Asgard + Midgard + Jotunheim (n'importe quel ordre)

---

## ⚡ Astuces

### Navigation
- Les portes **ROUGES** sont verrouillées
- Les portes **VERTES** sont déverrouillées
- Vous débloquez les portes en ramassant les clés

### Énigmes
- Approchez-vous de l'objet principal de chaque salle
- Appuyez sur **E** pour activer l'énigme
- Une interface interactive s'affiche
- Suivez les indices donnés dans chaque énigme

### Sauvegarde
- Sauvegardez régulièrement avec **S**
- Si vous quittez, rechargez avec **L** au prochain lancement
- La sauvegarde inclut tout : position, inventaire, énigmes résolues

### Victoire
Quand vous avez :
- ✅ Résolu les 3 énigmes
- ✅ Collecté les 3 artefacts

Un écran de victoire s'affiche automatiquement !

---

## 🎯 Checklist de Progression

- [ ] Explorer la salle d'entrée
- [ ] Entrer dans la salle grecque (porte du haut)
- [ ] Résoudre l'énigme grecque (Zeus, Poséidon, Hadès)
- [ ] Ramasser la Clé Grecque
- [ ] Retourner à l'entrée
- [ ] Entrer dans la salle égyptienne (porte de gauche)
- [ ] Résoudre l'énigme égyptienne (☥, 𓁹, 𓆣)
- [ ] Ramasser la Clé Égyptienne
- [ ] Retourner à l'entrée
- [ ] Entrer dans la salle nordique (porte de droite)
- [ ] Résoudre l'énigme nordique (Asgard, Midgard, Jotunheim)
- [ ] Ramasser la Clé Nordique
- [ ] Retourner à l'entrée
- [ ] Voir l'écran de victoire !

---

## 🆘 Problèmes Courants

### "ModuleNotFoundError: No module named 'pygame'"
→ Installez pygame : `pip install pygame`

### Le jeu est trop lent
→ Votre ordinateur devrait gérer 60 FPS sans problème

### Je ne peux pas ramasser un objet
→ Approchez-vous plus près (moins de 60 pixels) et appuyez sur **E**

### L'énigme ne s'affiche pas
→ Assurez-vous d'appuyer sur **E** près de l'autel/sarcophage/arbre

### Ma sauvegarde ne se charge pas
→ Vérifiez qu'un fichier `savegame.json` existe dans le dossier du jeu

---

## 📚 Fichiers du Projet

- **main.py** : Code source complet du jeu
- **README.md** : Documentation complète
- **SOLUTIONS.md** : Solutions détaillées et guide technique
- **QUICKSTART.md** : Ce fichier (démarrage rapide)
- **requirements.txt** : Dépendances Python
- **savegame.json** : Fichier de sauvegarde (créé automatiquement)

---

Bon jeu ! 🏛️✨
