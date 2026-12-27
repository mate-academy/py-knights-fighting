from copy import deepcopy

KNIGHTS = {
    "lancelot": {
        "name": "Lancelot",
        "power": 35,
        "hp": 100,
        "armour": [],
        "weapon": {
            "name": "Metal Sword",
            "power": 50,
        },
        "potion": None,
        "magic": {
            "name": "knight's defense",
            "effect": {
                "power": +0,
                "hp": +0,
                "protection": +20,
            }
        }
    },
    "arthur": {
        "name": "Arthur",
        "power": 45,
        "hp": 75,
        "armour": [
            {
                "part": "helmet",
                "protection": 15,
            },
            {
                "part": "breastplate",
                "protection": 20,
            },
            {
                "part": "boots",
                "protection": 10,
            }
        ],
        "weapon": {
            "name": "Two-handed Sword",
            "power": 55,
        },
        "potion": None,
        "magic": {
            "name": "Excalibur",
            "effect": {
                "power": +20,
                "hp": +0,
                "protection": +0,
            }
        }
    },
    "mordred": {
        "name": "Mordred",
        "power": 30,
        "hp": 90,
        "armour": [
            {
                "part": "breastplate",
                "protection": 15,
            },
            {
                "part": "boots",
                "protection": 10,
            }
        ],
        "weapon": {
            "name": "Poisoned Sword",
            "power": 60,
        },
        "potion": {
            "name": "Berserk",
            "effect": {
                "power": +15,
                "hp": -5,
                "protection": +10,
            }
        },
        "magic": {
            "name": "healing",
            "effect": {
                "power": +0,
                "hp": +20,
                "protection": +0,
            }
        }
    },
    "red_knight": {
        "name": "Red Knight",
        "power": 40,
        "hp": 70,
        "armour": [
            {
                "part": "breastplate",
                "protection": 25,
            }
        ],
        "weapon": {
            "name": "Sword",
            "power": 45
        },
        "potion": {
            "name": "Blessing",
            "effect": {
                "hp": +10,
                "power": +5,
            }
        },
        "magic": {
            "name": "fireball",
            "effect": {
                "power": +20,
                "hp": +0,
                "protection": +0,
            }
        }
    }
}


def _apply_modifier(knight: dict, key: str) -> None:
    modifier = knight.get(key)
    if modifier is None:
        return

    effect = modifier.get("effect", {})
    for stat in ("power", "protection", "hp"):
        if stat in effect:
            knight[stat] += effect[stat]


def _prepare_knight(knight: dict) -> None:
    knight["protection"] = sum(
        part["protection"] for part in knight.get("armour", [])
    )
    knight["power"] += knight["weapon"]["power"]
    _apply_modifier(knight, "potion")
    _apply_modifier(knight, "magic")


def _fight_pair(first: dict, second: dict) -> None:
    first["hp"] -= second["power"] - first["protection"]
    second["hp"] -= first["power"] - second["protection"]

    if first["hp"] <= 0:
        first["hp"] = 0
    if second["hp"] <= 0:
        second["hp"] = 0


def battle(knights_config: dict) -> dict:
    config = deepcopy(knights_config)

    for knight in config.values():
        _prepare_knight(knight)

    _fight_pair(config["lancelot"], config["mordred"])
    _fight_pair(config["arthur"], config["red_knight"])

    return {
        knight["name"]: knight["hp"]
        for knight in config.values()
    }


print(battle(KNIGHTS))
