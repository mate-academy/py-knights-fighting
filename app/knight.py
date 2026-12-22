from typing import TypedDict, NotRequired


class Armour(TypedDict):
    part: str
    protection: int


class Weapon(TypedDict):
    name: str
    power: int


class PotionEffect(TypedDict):
    hp: NotRequired[int]
    power: NotRequired[int]
    protection: NotRequired[int]


class Potion(TypedDict):
    name: str
    effect: PotionEffect


class KnightConfig(TypedDict):
    name: str
    power: int
    hp: int
    armour: list[Armour]
    weapon: Weapon
    potion: Potion | None


class Knight:
    def __init__(self, config: KnightConfig) -> None:
        self.config = config
        self.name = config["name"]

        self.power = self.get_power()
        self.hp = self.get_hp()
        self.protection = self.get_protection()

    def get_protection(self) -> int:
        protection = (self.get_potion_effect() or {}).get("protection", 0)

        for armour in self.config["armour"]:
            protection += armour["protection"]

        return protection

    def get_power(self) -> int:
        power = self.config["power"]
        weapon_power = self.config["weapon"]["power"]
        potion_power = (self.get_potion_effect() or {}).get("power", 0)
        total_power = power + weapon_power + potion_power
        return total_power

    def get_hp(self) -> int:
        hp = self.config["hp"]
        potion_hp = (self.get_potion_effect() or {}).get("hp", 0)
        total_hp = hp + potion_hp
        return total_hp

    def get_potion_effect(self) -> PotionEffect | None:
        potion = self.config["potion"]

        if potion is not None:
            return potion["effect"]

        return None

    def attack(self, opponent: "Knight") -> None:
        opponent.hp -= self.power - opponent.protection
        if opponent.hp <= 0:
            opponent.hp = 0
