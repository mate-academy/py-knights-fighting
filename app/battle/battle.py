from app.person.knight import Knight


class Battle:
    @staticmethod
    def check_fell(knight: Knight) -> None:
        if knight.hp <= 0:
            knight.hp = 0

    @staticmethod
    def battle(knight_name1: str,
               knight_name2: str,
               knight_name3: str,
               knight_name4: str,
               knights: list) -> dict:
        knight1 = Knight(knight_name1)
        knight2 = Knight(knight_name2)
        knight3 = Knight(knight_name3)
        knight4 = Knight(knight_name4)
        for knight in knights:
            if knight.name == knight_name1:
                knight1 = knight
            if knight.name == knight_name2:
                knight2 = knight
            if knight.name == knight_name3:
                knight3 = knight
            if knight.name == knight_name4:
                knight4 = knight
        knight1.hp -= knight2.power - knight1.protection
        knight2.hp -= knight1.power - knight2.protection
        knight3.hp -= knight4.power - knight3.protection
        knight4.hp -= knight3.power - knight4.protection
        knights_battle = [knight1, knight2, knight3, knight4]
        battle_result = {}
        for knight in knights_battle:
            Battle.check_fell(knight)
            battle_result[knight.name] = knight.hp
        return battle_result
