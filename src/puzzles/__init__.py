"""
Package des énigmes du jeu.

Ce package regroupe toutes les énigmes par civilisation :
- base : Classe de base Puzzle
- greek : Énigme grecque (Ordre des Olympiens)
- egyptian : Énigme égyptienne (Hiéroglyphes sacrés)
- nordic : Énigme nordique (Les neuf royaumes)
- roman : Énigme romaine (Chiffres romains)
- chinese : Énigme chinoise (Zodiaque chinois)
- maya : Énigme maya (Numération maya)
"""

from src.puzzles.base import Puzzle
from src.puzzles.greek import GreekPuzzle
from src.puzzles.egyptian import EgyptianPuzzle
from src.puzzles.nordic import NordicPuzzle
from src.puzzles.roman import RomanPuzzle
from src.puzzles.chinese import ChinesePuzzle
from src.puzzles.maya import MayaPuzzle

__all__ = [
    'Puzzle',
    'GreekPuzzle',
    'EgyptianPuzzle',
    'NordicPuzzle',
    'RomanPuzzle',
    'ChinesePuzzle',
    'MayaPuzzle'
]
