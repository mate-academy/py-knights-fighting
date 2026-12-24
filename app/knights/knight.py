class Knight:
    def __init__(
        self,
        name: str,
        hp: int,
        power: int,
        armour: list[dict],
        weapon: dict,
        potion: dict | None,
    ) -> None:
        self.name = name
        self.hp = hp
        self.power = power
        self.armour = armour
        self.weapon = weapon
        self.potion = potion

    @staticmethod
    def prepare_for_battle(knight: "Knight") -> dict[str, int]:
        armour_parts = knight.armour or []
        protection = sum(part["protection"] for part in armour_parts)
        power = knight.power + knight.weapon["power"]
        hp = knight.hp

        if knight.potion is not None:
            effect = knight.potion.get("effect") or {}
            hp += effect.get("hp", 0)
            power += effect.get("power", 0)
            protection += effect.get("protection", 0)

        return {
            "hp": hp,
            "power": power,
            "protection": protection,
        }
