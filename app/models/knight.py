from app.models.armour import Armour
from app.models.potion import Potion
from app.models.weapon import Weapon


class Knight:
    def __init__(
        self,
        name: str,
        power: int,
        hp: int,
        weapon: Weapon,
        armour: list[Armour],
        potion: Potion | None,
    ) -> None:
        self.name: str = name
        self.power: int = power
        self.hp: int = hp
        self.weapon: Weapon = weapon
        self.armour: list[Armour] = armour
        self.potion: Potion | None = potion
        self.protection: int = 0

    def take_damage(self, damage: int) -> None:
        self.hp = max(0, self.hp - damage)
