class ArmourPart:
    def __init__(self, element: dict) -> None:
        self.part = element["part"]
        self.protection = element["protection"]
