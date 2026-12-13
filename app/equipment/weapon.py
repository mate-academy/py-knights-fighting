class Weapon:
    def __init__(self, item: dict, knight: str) -> None:
        self.item = item
        self.knight = knight

    def equip_weapon(self) -> int:
        print(f'{self.knight} is equipped {self.item["name"]}')
        return self.item["power"]
