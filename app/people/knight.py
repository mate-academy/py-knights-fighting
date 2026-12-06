from app.people.items import Armour, Weapon, Potion


class Knight:
    def __init__(
            self,
            name: str,
            power: int,
            hp: int,
            weapon: Weapon,
            armour: list[Armour] | None = None,
            potion: Potion | None = None
    ) -> None:
        self.name = name
        self.power = power
        self.hp = hp
        self.weapon = weapon
        self.potion = potion
        self.protection = 0

        if armour is None:
            self.armour = []
        else:
            self.armour = armour

    @property
    def hp(self) -> int:
        return self._hp

    @hp.setter
    def hp(self, value: int) -> None:
        self._hp = max(0, value)

    def __equip_armor(self) -> None:
        self.protection = sum([piece.protection for piece in self.armour])

    def __equip_weapon(self) -> None:
        self.power += self.weapon.power

    def __drink_potion(self) -> None:
        if self.potion is not None:
            self.power += self.potion.effect.power
            self.hp += self.potion.effect.hp
            self.protection += self.potion.effect.protection

    def prepare_to_battle(self) -> None:
        self.__equip_armor()
        self.__equip_weapon()
        self.__drink_potion()

    def duel(self, other: Knight) -> None:
        self.hp -= other.power - self.protection
        other.hp -= self.power - other.protection
