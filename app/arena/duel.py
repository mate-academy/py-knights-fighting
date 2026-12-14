from app.knights.knight import Knight


def duel(first_knight: Knight, second_knight: Knight) -> None:
    first_power = first_knight.power
    second_power = second_knight.power

    first_knight.take_hit(second_power)
    second_knight.take_hit(first_power)
