from app.knights.weapon import Weapon
from app.knights.armour import Armour
from app.knights.potion import Potion


class Knight:

    def __init__(self, name: str,
                 power: int,
                 hp: int,
                 armour: list[Armour],
                 weapon: Weapon,
                 potion: Potion | None) -> None:
        self.name = name
        self.power = power
        self.hp = hp
        self.armour = armour
        self.weapon = weapon
        self.potion = potion
        self.protection = 0

    def apply_armour(self) -> None:
        for armour in self.armour:
            self.protection += armour.protection

    def apply_weapon(self) -> None:
        self.power += self.weapon.power

    def apply_potion(self) -> None:
        if self.potion is not None:
            if self.potion.effect is not None:
                self.power += self.potion.effect.power  or 0
                self.protection += self.potion.effect.protection or 0
                self.hp += self.potion.effect.hp  or 0
