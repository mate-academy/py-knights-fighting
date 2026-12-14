from app.knights_fighting.preparation import Knight


def knights_battle(first_knight: Knight, second_knight: Knight) -> None:
    first_knight.hp -= second_knight.power - first_knight.protection
    second_knight.hp -= first_knight.power - second_knight.protection

    for knight in (first_knight, second_knight):
        knight.hp = max(knight.hp, 0)
