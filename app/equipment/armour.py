class Armour:
    def __init__(self, items: list, knight: str) -> None:
        self.items = items
        self.knight = knight

    def equip_armour(self) -> int:
        defence = 0
        for item in self.items:
            print(f'{self.knight} is equipped {item["part"]}')
            defence += item["protection"]
        return defence
