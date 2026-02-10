#!/usr/bin/env python3
"""
Script de test pour vérifier que le jeu se lance correctement.
Ce script vérifie les imports et la structure de base sans lancer la fenêtre.
"""

import sys

def test_imports():
    """Teste que tous les imports nécessaires fonctionnent."""
    print("🔍 Test des imports...")
    try:
        import pygame
        print("  ✅ Pygame importé avec succès")
        print(f"     Version: {pygame.version.ver}")
    except ImportError as e:
        print(f"  ❌ Erreur d'import Pygame: {e}")
        print("     Installation: pip install pygame")
        return False

    try:
        import json
        print("  ✅ JSON importé avec succès")
    except ImportError as e:
        print(f"  ❌ Erreur d'import JSON: {e}")
        return False

    return True


def test_game_structure():
    """Teste que les classes du jeu sont bien définies."""
    print("\n🔍 Test de la structure du jeu...")
    try:
        # Import temporaire pour tester
        import importlib.util
        spec = importlib.util.spec_from_file_location("main", "main.py")
        main = importlib.util.module_from_spec(spec)

        # Ne pas exécuter, juste vérifier la syntaxe
        with open("main.py", "r", encoding="utf-8") as f:
            code = f.read()

        # Vérifier la présence des classes principales
        required_classes = [
            "Player",
            "Room",
            "Puzzle",
            "GreekPuzzle",
            "EgyptianPuzzle",
            "NordicPuzzle",
            "Door",
            "InteractiveObject",
            "Item",
            "Game"
        ]

        for class_name in required_classes:
            if f"class {class_name}" in code:
                print(f"  ✅ Classe {class_name} trouvée")
            else:
                print(f"  ❌ Classe {class_name} manquante")
                return False

        return True

    except Exception as e:
        print(f"  ❌ Erreur lors du test de structure: {e}")
        return False


def test_file_structure():
    """Teste que tous les fichiers du projet sont présents."""
    print("\n🔍 Test des fichiers du projet...")
    import os

    required_files = [
        "main.py",
        "README.md",
        "SOLUTIONS.md",
        "QUICKSTART.md",
        "NOTES_ORAL.md",
        "requirements.txt"
    ]

    all_present = True
    for filename in required_files:
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            print(f"  ✅ {filename} ({size} octets)")
        else:
            print(f"  ❌ {filename} manquant")
            all_present = False

    return all_present


def test_code_stats():
    """Affiche des statistiques sur le code."""
    print("\n📊 Statistiques du code...")
    try:
        with open("main.py", "r", encoding="utf-8") as f:
            lines = f.readlines()

        total_lines = len(lines)
        code_lines = sum(1 for line in lines if line.strip() and not line.strip().startswith("#"))
        comment_lines = sum(1 for line in lines if line.strip().startswith("#"))
        blank_lines = sum(1 for line in lines if not line.strip())

        print(f"  📝 Lignes totales: {total_lines}")
        print(f"  💻 Lignes de code: {code_lines}")
        print(f"  💬 Commentaires: {comment_lines}")
        print(f"  ⬜ Lignes vides: {blank_lines}")

        # Compter les classes
        class_count = sum(1 for line in lines if line.strip().startswith("class "))
        print(f"  🏗️  Classes: {class_count}")

        # Compter les fonctions
        def_count = sum(1 for line in lines if line.strip().startswith("def "))
        print(f"  ⚙️  Fonctions/Méthodes: {def_count}")

    except Exception as e:
        print(f"  ❌ Erreur lors du calcul des statistiques: {e}")


def main():
    """Fonction principale de test."""
    print("=" * 60)
    print("🎮 Test du Projet: Le Temple des Dieux Oubliés")
    print("=" * 60)

    tests = [
        ("Imports", test_imports),
        ("Structure du jeu", test_game_structure),
        ("Fichiers du projet", test_file_structure)
    ]

    results = []
    for name, test_func in tests:
        result = test_func()
        results.append((name, result))

    # Statistiques
    test_code_stats()

    # Résumé
    print("\n" + "=" * 60)
    print("📋 RÉSUMÉ DES TESTS")
    print("=" * 60)

    all_passed = True
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
        if not result:
            all_passed = False

    print("=" * 60)

    if all_passed:
        print("✨ Tous les tests sont passés avec succès!")
        print("\n🚀 Lancement du jeu:")
        print("   python3 main.py")
        return 0
    else:
        print("⚠️  Certains tests ont échoué. Vérifiez les erreurs ci-dessus.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
