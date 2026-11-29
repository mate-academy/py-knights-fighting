class Knight:
    def __init__(self,
                 name: str,
                 power: int,
                 hp: int,
                 armour: list = None,
                 weapon: dict = None,
                 potion: dict = None,
                 protection: int = 0) -> None:
        self.name = name
        self.power = power
        self.hp = hp
        self.armour = armour
        self.weapon = weapon
        self.potion = potion
        self.protection = protection


# if __name__ == "__main__":
#     def __str__(self) -> str:
#         return (f"name{self.name} with power {self.power} "
#                 f"and hp {self.hp}, "
#                 f"which have armor {self.armor},"
#                 f" weapon {self.weapon}, "
#                 f"potion {self.potion}")
