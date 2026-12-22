class Knight:
    def __init__(
        self,
        name: str,
        power: int,
        hp: int,
        protection: int
    ) -> None:
        self.name = name
        self.power = power
        self.hp = hp
        self.protection = protection

    @classmethod
    def from_config(cls, config: dict) -> "Knight":
        armour = config.get("armour") or []
        protection = sum(item["protection"] for item in armour)
        power = config["power"] + config["weapon"]["power"]
        hp = config["hp"]

        potion = config["potion"]
        if isinstance(potion, dict):
            effect = potion.get("effect")
            if isinstance(effect, dict):
                power += effect.get("power", 0)
                protection += effect.get("protection", 0)
                hp += effect.get("hp", 0)

        return cls(
            name=config["name"],
            power=power,
            hp=hp,
            protection=protection

        )

    def take_damage(self, opponent_power: int) -> None:
        damage = opponent_power - self.protection
        if damage > 0:
            self.hp -= damage
        if self.hp < 0:
            self.hp = 0
