from app.knights.knight import Knight


def duel(first: Knight, second: Knight) -> None:
    first.prepare_for_battle()
    second.prepare_for_battle()

    first.take_hit(second)
    second.take_hit(first)
