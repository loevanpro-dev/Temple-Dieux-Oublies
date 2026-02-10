"""
Module de narration et d'ambiance du jeu.
"""

# Messages d'entrée dans les salles
ROOM_ENTRIES = {
    "entrance": [
        "Vous pénétrez dans le hall principal du temple...",
        "Trois portes mystérieuses s'offrent à vous.",
        "L'air est chargé de magie ancienne."
    ],
    "greek": [
        "Les colonnes majestueuses du Panthéon grec se dressent devant vous.",
        "Vous ressentez la présence des dieux de l'Olympe.",
        "Un autel antique trône au centre de la salle."
    ],
    "egyptian": [
        "Vous entrez dans le tombeau d'un pharaon oublié.",
        "Des hiéroglyphes dorés ornent les murs de pierre.",
        "L'odeur du sable ancien emplit vos poumons."
    ],
    "nordic": [
        "Le froid glacial du Niflheim vous saisit.",
        "Les runes d'Yggdrasil brillent d'une lueur mystique.",
        "Vous entendez le souffle du vent du Nord."
    ],
    "roman": [
        "Vous pénétrez dans le Forum Romain, cœur de l'Empire.",
        "Le marbre blanc brille sous la lumière des colonnes pourpres.",
        "Vous entendez l'écho des légions antiques."
    ],
    "chinese": [
        "Le Temple du Dragon vous accueille dans sa splendeur rouge et or.",
        "L'encens flotte dans l'air, porteur de sagesse millénaire.",
        "Les lanternes dansent au rythme de votre respiration."
    ],
    "maya": [
        "La jungle ancestrale enveloppe la pyramide de Kukulkan.",
        "Des glyphes mystérieux ornent les stèles de pierre.",
        "Le chant des oiseaux tropicaux résonne dans la canopée."
    ]
}

# Messages lors de l'activation des énigmes
PUZZLE_ACTIVATIONS = {
    "greek": [
        "L'autel d'Olympe s'illumine !",
        "Les noms des dieux apparaissent en lettres d'or...",
        "Quelle est la hiérarchie des trois frères olympiens ?"
    ],
    "egyptian": [
        "Le sarcophage sacré s'ouvre lentement...",
        "Des symboles mystiques dansent dans les airs.",
        "Déchiffrez le code des anciens pharaons !"
    ],
    "nordic": [
        "L'arbre Yggdrasil frémit de pouvoir !",
        "Les neuf royaumes se révèlent à vos yeux.",
        "Identifiez les trois mondes principaux !"
    ],
    "roman": [
        "La colonne impériale s'anime d'une lumière pourpre !",
        "Les chiffres de Rome dansent devant vos yeux.",
        "Prouvez votre connaissance des mathématiques impériales !"
    ],
    "chinese": [
        "L'autel du Dragon crache une flamme d'or !",
        "Le zodiaque chinois se déploie dans toute sa splendeur.",
        "Trouvez l'harmonie entre le temps et les animaux sacrés !"
    ],
    "maya": [
        "L'autel de Kukulkan vibre d'une énergie primordiale !",
        "Les glyphes de numération s'illuminent.",
        "Déchiffrez le langage mathématique des anciens Mayas !"
    ]
}

# Messages de succès
SUCCESS_MESSAGES = {
    "greek": [
        "Les dieux de l'Olympe vous accordent leur faveur !",
        "Un éclat doré apparaît : la Clé Grecque !",
        "Vous avez prouvé votre connaissance de la mythologie grecque."
    ],
    "egyptian": [
        "Les gardiens du tombeau vous reconnaissent digne !",
        "La Clé Égyptienne se matérialise dans un halo doré.",
        "Les secrets des pharaons vous sont révélés."
    ],
    "nordic": [
        "Les Nornes tissent votre destin favorablement !",
        "La Clé Nordique apparaît, brillante comme la glace.",
        "Vous maîtrisez les mystères d'Asgard !"
    ],
    "roman": [
        "L'Empire vous reconnaît digne de ses secrets !",
        "La Clé Romaine se matérialise dans un éclat pourpre.",
        "La sagesse de César vous appartient !"
    ],
    "chinese": [
        "Le Dragon céleste vous bénit !",
        "La Clé Chinoise apparaît, brillante comme l'or impérial.",
        "Vous maîtrisez les cycles du zodiaque !"
    ],
    "maya": [
        "Kukulkan le serpent à plumes vous honore !",
        "La Clé Maya se révèle, turquoise éclatante.",
        "Vous avez percé les mystères des glyphes mayas !"
    ]
}

# Messages d'échec
FAILURE_MESSAGES = {
    "greek": "Les dieux grondent de mécontentement... Réessayez !",
    "egyptian": "Les hiéroglyphes se brouillent... Ce n'est pas la bonne combinaison.",
    "nordic": "Yggdrasil tremble... Les royaumes se referment.",
    "roman": "Les légions romaines bloquent votre chemin... Réessayez !",
    "chinese": "Le Dragon secoue sa tête... Ce n'est pas la bonne harmonie.",
    "maya": "Kukulkan refuse votre offrande... Recalculez !"
}

# Indices subtils
HINTS = {
    "greek": "Les trois frères qui se sont partagé le monde après la chute des Titans...",
    "egyptian": "Cherchez les symboles de la Vie, de la Protection et de la Renaissance.",
    "nordic": "Les dieux, les hommes et les géants ont chacun leur royaume...",
    "roman": "XII plus VIII... Les chiffres romains se combinent par addition simple.",
    "chinese": "Le cycle du zodiaque chinois se répète tous les 12 ans... Calculez !",
    "maya": "Les points valent 1, les barres valent 5... Additionnez pour trouver le nombre."
}

# Objectifs du jeu
OBJECTIVES = [
    {
        "id": 1,
        "title": "Explorer le Temple",
        "description": "Visitez les six salles mythologiques",
        "rooms_required": ["greek", "egyptian", "nordic", "roman", "chinese", "maya"]
    },
    {
        "id": 2,
        "title": "Résoudre les Énigmes",
        "description": "Déchiffrez les six énigmes anciennes",
        "puzzles_required": 6
    },
    {
        "id": 3,
        "title": "Collecter les Artefacts",
        "description": "Trouvez les six clés sacrées",
        "keys_required": ["Clé Grecque", "Clé Égyptienne", "Clé Nordique", "Clé Romaine", "Clé Chinoise", "Clé Maya"]
    }
]

# Message de victoire final
VICTORY_MESSAGE = [
    "🏛️ FÉLICITATIONS, EXPLORATEUR ! 🏛️",
    "",
    "Vous avez déchiffré les secrets du Temple des Dieux Oubliés !",
    "",
    "Les trois civilisations anciennes vous reconnaissent comme",
    "un maître de la mythologie et de la sagesse antique.",
    "",
    "Les portes du temple s'ouvrent...",
    "Votre nom sera gravé dans les annales de l'histoire !",
]

# Messages d'ambiance aléatoires (à afficher périodiquement)
AMBIENT_MESSAGES = {
    "entrance": [
        "Le temple résonne d'échos anciens...",
        "Une brise mystérieuse traverse le hall...",
        "Les ombres dansent sur les murs de pierre..."
    ],
    "greek": [
        "Vous entendez le tonnerre de Zeus au loin...",
        "Un parfum d'ambroisie flotte dans l'air...",
        "Les colonnes murmurent les légendes d'antan..."
    ],
    "egyptian": [
        "Le sable craque sous vos pas...",
        "Une lueur dorée scintille sur les hiéroglyphes...",
        "Vous sentez le regard des statues anciennes..."
    ],
    "nordic": [
        "Le vent glacial hurle comme un loup...",
        "Des cristaux de glace tintent doucement...",
        "Les runes pulsent d'une énergie mystique..."
    ]
}


def get_room_entry_message(room_theme: str) -> str:
    """Retourne un message d'entrée pour une salle."""
    messages = ROOM_ENTRIES.get(room_theme, ["Vous entrez dans une nouvelle salle."])
    return " ".join(messages)


def get_puzzle_activation_message(room_theme: str) -> str:
    """Retourne un message d'activation d'énigme."""
    messages = PUZZLE_ACTIVATIONS.get(room_theme, ["Une énigme s'active..."])
    return " ".join(messages)


def get_success_message(room_theme: str) -> str:
    """Retourne un message de succès."""
    messages = SUCCESS_MESSAGES.get(room_theme, ["Énigme résolue !"])
    return " ".join(messages)


def get_failure_message(room_theme: str) -> str:
    """Retourne un message d'échec."""
    return FAILURE_MESSAGES.get(room_theme, "Mauvaise réponse...")


def get_hint(room_theme: str) -> str:
    """Retourne un indice pour une énigme."""
    return HINTS.get(room_theme, "")


def format_objectives_status(game) -> list:
    """Formate l'état des objectifs pour l'affichage."""
    status = []

    # Objectif 1 : Explorer
    visited_rooms = [name for name, room in game.rooms.items()
                    if room.visited and name != "entrance"]
    obj1_done = len(visited_rooms) >= 6
    status.append(f"{'✓' if obj1_done else '○'} Explorer les 6 salles ({len(visited_rooms)}/6)")

    # Objectif 2 : Résoudre
    solved_puzzles = sum(1 for room in game.rooms.values()
                        if room.puzzle and room.puzzle.is_solved)
    obj2_done = solved_puzzles >= 6
    status.append(f"{'✓' if obj2_done else '○'} Résoudre 6 énigmes ({solved_puzzles}/6)")

    # Objectif 3 : Collecter
    keys_count = len([item for item in game.player.inventory
                     if "Clé" in item.name])
    obj3_done = keys_count >= 6
    status.append(f"{'✓' if obj3_done else '○'} Collecter 6 clés ({keys_count}/6)")

    return status
