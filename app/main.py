from app.knight.armour_part import ArmourPart
from app.knight.weapon import Weapon
from app.knight.potion import Potion
from app.knight.effect import Effect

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


class Knight:
    def __init__(self, config: dict) -> None:
        self.name = config["name"]
        self.power = config["power"]
        self.hp = config["hp"]
        self.armour = [ArmourPart(element) for element in config["armour"]]
        self.weapon = Weapon(config["weapon"])
        self.potion = Potion(config["potion"]) if config["potion"] else None
        self.protection = 0

    def apply_armour_part(self, armour_part: ArmourPart) -> None:
        self.protection += armour_part.protection

    def apply_armour(self) -> None:
        for armour_part in self.armour:
            self.apply_armour_part(armour_part)

    def apply_weapon(self) -> None:
        self.power += self.weapon.power

    def apply_effect(self, effect: Effect) -> None:
        self.power += effect.power
        self.hp += effect.hp
        self.protection += effect.protection

    def apply_potion(self) -> None:
        self.apply_effect(self.potion.effect)

    def calculate_stats(self) -> None:
        self.apply_armour()
        self.apply_weapon()
        if self.potion:
            self.apply_potion()


def duel(knight: Knight, knight2: Knight) -> None:
    knight.calculate_stats()
    knight2.calculate_stats()
    knight.hp -= knight2.power - knight.protection
    knight2.hp -= knight.power - knight2.protection
    knight.hp = max(knight.hp, 0)
    knight2.hp = max(knight2.hp, 0)


def battle(knights: dict) -> dict:
    list_of_knights = [Knight(config) for name, config in knights.items()]
    duel(list_of_knights[0], list_of_knights[2])
    duel(list_of_knights[1], list_of_knights[3])
    return {knight.name: knight.hp for knight in list_of_knights}
