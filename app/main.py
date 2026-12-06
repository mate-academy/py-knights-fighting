from app.people.items import Armour, Weapon, Potion
from app.people.knight import Knight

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
        }
    }
}


def create_knights(knights_config: dict) -> dict:
    knights = {}
    for key, value in knights_config.items():
        armor = []
        for piece in value["armour"]:
            armor.append(Armour(piece["part"], piece["protection"]))

        weapon = Weapon(
            value["weapon"]["name"],
            value["weapon"]["power"],
        )

        if value["potion"] is not None:
            potion = Potion(
                value["potion"]["name"],
                value["potion"]["effect"]
            )
        else:
            potion = None

        knights[key] = (Knight(
            name=value["name"],
            power=value["power"],
            hp=value["hp"],
            armour=armor,
            weapon=weapon,
            potion=potion,
        ))

    return knights


def battle(knights_config: dict) -> dict:
    # CREATE KNIGHTS:
    knights = create_knights(knights_config)

    # BATTLE PREPARATIONS:
    for knight in knights.values():
        knight.prepare_to_battle()

    # BATTLE:
    knights["lancelot"].duel(knights["mordred"])
    knights["arthur"].duel(knights["red_knight"])

    return {
        knight.name: knight.hp
        for knight in knights.values()
    }
