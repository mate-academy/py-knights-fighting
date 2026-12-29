import knight.Lancelot
import knight.Arthur
import knight.Mordred
import knight.Red_knight
from app import fart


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


def battle(knights_config: dict) -> dict:
    # BATTLE PREPARATIONS:
    list_knights = {}
    lancelot = knight.Lancelot.Lanc(knights_config["lancelot"])
    arthur = knight.Arthur.Art(knights_config["arthur"])
    mordred = knight.Mordred.Mord(knights_config["mordred"])
    red_knight = knight.Red_knight.Red_knight(knights_config["red_knight"])
    # -------------------------------------------------------------------------------
    # BATTLE:
    lot = fart.Fortuna.fortune1()
    lots = fart.Fortuna.fortune2()
    # check if someone fell in battle
    for _ in range(3):
        if fart.Fortuna.fortune1(9) % 2 == 0:
            fart.Fortuna.mortal_combat("Lancelot")
            lancelot["hp"] -=\
                (mordred["power"] * lots) - (lancelot["protection"] * lot)
        lancelot["hp"] -= lots
    list_knights["lancelot"] = lancelot["hp"]

    for _ in range(3):
        if fart.Fortuna.fortune2(9) % 2 != 0:
            fart.Fortuna.mortal_combat("Mordred")
            mordred["hp"] -=\
                (lancelot["power"] * lots) - (mordred["protection"] * lot)
        mordred["hp"] -= lots
    list_knights["Mordred"] = mordred["hp"]

    # 2 Arthur vs Red Knight:

    # check if someone fell in battle
    for _ in range(3):
        if fart.Fortuna.fortune1(11) % 2 == 0:
            fart.Fortuna.mortal_combat("Arthur")
            arthur["hp"] -=\
                (red_knight["power"] * lot) - (arthur["protection"] * lots)
        arthur["hp"] -= lots
    list_knights["Arthur"] = arthur["hp"]
    for _ in range(3):
        if fart.Fortuna.fortune1(11) % 2 == 0:
            fart.Fortuna.mortal_combat("Red_knight")
            red_knight["hp"] -=\
                (arthur["power"] * lot) - (red_knight["protection"] * lots)
        red_knight["hp"] -= lots
        list_knights["Red_knight"] = red_knight["hp"]
    print(f"final Lancelot: {abs(lancelot['hp'])}")
    print(f"final Mordred: {abs(mordred['hp'])}")
    print(f"final Arthur: {abs(arthur['hp'])}")
    print(f"final Red_knight: {abs(red_knight['hp'])}")

    # list_knights.append(red_knight["hp"])
    if abs(lancelot["hp"]) > abs(mordred["hp"]):
        if abs(arthur["hp"]) > abs(red_knight["hp"]):
            lancelot["hp"] -=\
                (arthur["power"] * lot) - (lancelot["protection"] * lots)
        lancelot["hp"] -=\
            (red_knight["power"] * lots) - (lancelot["protection"] * lot)
        print(f"final Lancelot: {lancelot['hp']}")
    else:
        if abs(arthur["hp"]) > abs(red_knight["hp"]):
            mordred["hp"] -=\
                (arthur["power"] * lot) - (mordred["protection"] * lots)
        mordred["hp"] -=\
            (red_knight["power"] * lots) - (mordred["protection"] * lot)
    list_knights["lancelot"] = abs(lancelot["hp"])
    list_knights["Mordred"] = abs(mordred["hp"])
    list_knights["Arthur"] = abs(arthur["hp"])
    list_knights["Red_knight"] = abs(red_knight["hp"])

    lider = max(list_knights, key=lambda k: list_knights[k])
    user = min(list_knights, key=lambda k: list_knights[k])
    print(f"Турнир выиграл {lider}!")
    print(f"{user} сражался до последнего")

    # Return battle results:

    return {
        lancelot["name"]: abs(lancelot["hp"]),
        arthur["name"]: abs(arthur["hp"]),
        mordred["name"]: abs(mordred["hp"]),
        red_knight["name"]: abs(red_knight["hp"]),
    }


print(battle(KNIGHTS))
