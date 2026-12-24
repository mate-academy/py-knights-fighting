class Knight:
    def __init__(
            self,
            name: str,
            hp: int,
            power: int,
            armour: list,
            weapon: dict,
            potion: dict | None
    ) -> None:
        self.name = name
        self.hp = hp
        self.power = power
        self.armour = armour
        self.weapon = weapon
        self.potion = potion

    @staticmethod
    def prepare_for_battle(knight: "Knight") -> dict[str, int]:
        protection = sum(part["protection"] for part in knight.armour)
        power = knight.power + knight.weapon["power"]
        hp = knight.hp
        if knight.potion is not None:
            effect = knight.potion["effect"]
            hp += effect.get("hp", 0)
            power += effect.get("power", 0)
            protection += effect.get("protection", 0)
        return {
            "hp": hp,
            "power": power,
            "protection": protection,
        }
