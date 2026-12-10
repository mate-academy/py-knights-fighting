class Knight:
    def __init__(self, stats: dict) -> None:
        self.name = stats["name"]
        self.hp = stats["hp"]
        self.power = stats["power"]
        self.protection = 0

        self.equip_armour(stats["armour"])
        self.equip_weapon(stats["weapon"])
        self.drink_potion(stats["potion"])

    def equip_armour(self, armour_list: list) -> None:
        for part in armour_list:
            self.protection += part["protection"]

    def equip_weapon(self, weapon: dict) -> None:
        self.power += weapon["power"]

    def drink_potion(self, potion: dict | None) -> None:
        if potion is not None:
            effects = potion["effect"]
            self.hp += effects.get("hp", 0)
            self.power += effects.get("power", 0)
            self.protection += effects.get("protection", 0)
