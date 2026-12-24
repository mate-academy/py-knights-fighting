from app.knights.knight import Knight


def duel(first: Knight, second: Knight) -> None:
    for knight in (first, second):
        knight.prepare_for_battle()

    first.take_hit(second)
    second.take_hit(first)
