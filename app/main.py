class Knight():
    def __init__(
        self,
        name: str,
        power: int,
        hp: int,
    ) -> None:
        self.name = name
        self.power = power
        self.hp = hp
        self.protection = 0

    def prepare(self, weapon: dict, armour: dict, potion: dict) -> None:
        if weapon:
            self.power += weapon["power"]
        else:
            raise Exception("Weapon can't be empty!")

        if armour:
            for part in armour:
                self.protection += part["protection"]

        if potion:
            effect = potion["effect"]
            for name in effect:
                if name == "hp":
                    self.hp += effect[name]
                elif name == "power":
                    self.power += effect[name]
                elif name == "protection":
                    self.protection += effect[name]

    def fight(self, opponent: "Knight") -> None:

        self.hp -= opponent.power - self.protection
        opponent.hp -= self.power - opponent.protection

        if self.hp <= 0:
            self.hp = 0
        if opponent.hp <= 0:
            opponent.hp = 0


def battle(knights: dict) -> dict:
    fighters = {}
    result = {}

    for name, data in knights.items():
        knight_obj = Knight(
            data["name"],
            data["power"],
            data["hp"]
        )
        knight_obj.prepare(
            data["weapon"],
            data["armour"],
            data["potion"]
        )

        fighters[name] = knight_obj

    fighters["lancelot"].fight(fighters["mordred"])
    fighters["arthur"].fight(fighters["red_knight"])

    for _, data in fighters.items():
        result[data.name] = data.hp

    return result
