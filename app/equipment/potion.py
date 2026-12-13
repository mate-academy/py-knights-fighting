class Potion:
    def __init__(self, item: dict | None, knight: str) -> None:
        self.item = item
        self.knight = knight

    def drink_potion(self) -> dict:
        if self.item is not None:
            print(f'{self.knight} drank potion: {self.item["name"]}')
            return self.item["effect"]
        else:
            return {}
