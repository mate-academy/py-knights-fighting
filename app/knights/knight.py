from __future__ import annotations


class Knight:
    def __init__(
            self,
            name: str,
            power: int,
            hp: int,
            armour: list[dict],
            weapon: dict,
            potion: dict | None,
    ) -> None:
        self.name = name
        self.power = power
        self.hp = hp
        self.armour = armour
        self.protection = 0
        self.weapon = weapon
        self.potion = potion

    def wear_armour(self) -> None:
        for armour_part in self.armour:
            self.protection += armour_part["protection"]

    def take_weapon(self) -> None:
        self.power += self.weapon["power"]

    def drink_potion(self) -> None:
        if self.potion is None:
            return

        for key, value in self.potion["effect"].items():
            if key == "hp":
                self.hp += value
            elif key == "power":
                self.power += value
            elif key == "protection":
                self.protection += value

    def prepare_for_battle(self) -> None:
        self.wear_armour()
        self.take_weapon()
        self.drink_potion()

    def take_hit(self, enemy: Knight) -> None:
        self.hp -= enemy.power - self.protection
        if self.hp <= 0:
            self.hp = 0
