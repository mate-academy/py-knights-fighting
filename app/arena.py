from app.knight import Knight


def fight(first_knight: Knight, second_knight: Knight) -> None:
    first_knight.hp -= max(0, second_knight.power - first_knight.protection)
    second_knight.hp -= max(0, first_knight.power - second_knight.protection)

    first_knight.hp = max(0, first_knight.hp)
    second_knight.hp = max(0, second_knight.hp)
