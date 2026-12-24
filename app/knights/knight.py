class Knight:
    def __init__(self, name: str, config: dict) -> None:
        knight = config[name]
        self.name = knight["name"]
        self.hp = knight["hp"]
        self.power = knight["power"]
        self.armour = knight["armour"]
        self.weapon = knight["weapon"]
        self.potion = knight["potion"]
        self.protection = 0

    def apply_armour(self) -> None:
        for armour_part in self.armour:
            self.protection += armour_part["protection"]

    def apply_weapon(self) -> None:
        self.power += self.weapon["power"]

    def apply_potion(self) -> None:
        if self.potion is not None:
            effect = self.potion["effect"]
            self.power += effect.get("power", 0)
            self.protection += effect.get("protection", 0)
            self.hp += effect.get("hp", 0)

    def take_damage(self, enemy_power: int) -> None:
        self.hp -= enemy_power - self.protection
        if self.hp <= 0:
            self.hp = 0
