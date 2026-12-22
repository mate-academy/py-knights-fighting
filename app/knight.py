from __future__ import annotations


class Knight:
    def __init__(self, config: dict) -> None:
        self.name = config["name"]
        self.power = config["power"]
        self.hp = config["hp"]
        self.armour = config["armour"]
        self.weapon = config["weapon"]
        self.potion = config["potion"]
        self.protection = 0

    def prepare_for_battle(self) -> Knight:
        for part in self.armour:
            self.protection += part["protection"]

        self.power += self.weapon["power"]

        if self.potion is not None:
            effects = self.potion["effect"]
            self.power += effects.get("power", 0)
            self.protection += effects.get("protection", 0)
            self.hp += effects.get("hp", 0)

        return self
