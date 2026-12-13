from app.equipment.armour import Armour
from app.equipment.potion import Potion
from app.equipment.weapon import Weapon


class Knight:
    def __init__(
            self,
            name: str,
            power: int,
            hp: int,
            armour: list,
            weapon: dict,
            potion: dict | None
    ) -> None:
        self.name = name
        self.power = power
        self.hp = hp
        self.armour = Armour(armour, name)
        self.weapon = Weapon(weapon, name)
        self.potion = Potion(potion, name)
        self.protection = 0

    def prepare_for_battle(self) -> None:
        self.protection += self.armour.equip_armour()
        self.power += self.weapon.equip_weapon()
        effects = self.potion.drink_potion()
        if "power" in effects:
            self.power += effects["power"]
        if "hp" in effects:
            self.hp += effects["hp"]
        if "protection" in effects:
            self.protection += effects["protection"]
