class FightActions:

    @staticmethod
    def start_versus(attacker: dict, defender: dict) -> None:
        for _ in range(2):
            defender["hp"] -= attacker["power"] - defender["protection"]
            defender, attacker = attacker, defender

    @staticmethod
    def who_fell_check(knight1: dict, knight2: dict) -> None:
        for knight in [knight1, knight2]:
            if knight["hp"] <= 0:
                knight["hp"] = 0
