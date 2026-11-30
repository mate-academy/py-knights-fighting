class Knight:
    def __init__(self,
                 name: str,
                 power: int,
                 hp: int,
                 weapon: dict,
                 armour: list[dict] | None = None,
                 potion: dict | None = None) -> None:
        self.name = name
        self.power = power
        self.hp = hp
        self.armour = armour
        self.weapon = weapon
        self.potion = potion
        self.protection = 0

    @property
    def weapon(self) -> dict:
        return self._weapon

    @weapon.setter
    def weapon(self, weapon: dict) -> None:
        if (not isinstance(weapon["name"], str)
                or not isinstance(weapon["power"], int)):
            raise TypeError(
                "Weapon name must be a str and power must be an int")
        self._weapon = weapon

    def prepare(self) -> None:
        if self.armour is not None:
            for our_armour in self.armour:
                self.protection += our_armour["protection"]
        self.power += self.weapon["power"]
        if self.potion is not None:
            if "power" in self.potion["effect"]:
                self.power += self.potion["effect"]["power"]
            if "protection" in self.potion["effect"]:
                self.protection += self.potion["effect"]["protection"]
            if "hp" in self.potion["effect"]:
                self.hp += self.potion["effect"]["hp"]

    def take_damage(self, other_knight: Knight) -> None:
        self.hp -= other_knight.power - self.protection
        if self.hp < 0:
            self.hp = 0
