from app.knights import Knight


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


def battle(knights: dict) -> dict:
    # create class instances and prepare for battle
    knight_dict = {}
    for knight in knights.values():
        knight_dict[knight["name"]] = (Knight(knight["name"], knight["power"],
                                              knight["hp"], knight["armour"],
                                              knight["weapon"],
                                              knight["potion"]))
        knight_dict[knight["name"]].battle_preparation()
    # -------------------------------------------------------------------------------
    # BATTLE:

    # 1 Lancelot vs Mordred:
    knight_dict["Lancelot"].battle_knight(knight_dict["Mordred"])

    # 2 Arthur vs Red Knight:
    knight_dict["Arthur"].battle_knight(knight_dict["Red Knight"])

    # Return battle results:
    return {
        knight_dict["Lancelot"].name: knight_dict["Lancelot"].hp,
        knight_dict["Arthur"].name: knight_dict["Arthur"].hp,
        knight_dict["Mordred"].name: knight_dict["Mordred"].hp,
        knight_dict["Red Knight"].name: knight_dict["Red Knight"].hp
    }


if __name__ == "__main__":
    print(battle(KNIGHTS))
