from app.arena.duel import duel
from app.config.knights import KNIGHTS
from app.knights.knight import Knight


DUELS = [
    ("lancelot", "mordred"),
    ("arthur", "red_knight"),
]


def battle(knights_config: dict) -> dict:
    knights = {
        knight_key: Knight.from_config(knight_config)
        for knight_key, knight_config in knights_config.items()
    }

    for first_key, second_key in DUELS:
        duel(knights[first_key], knights[second_key])

    return {knight.name: knight.hp for knight in knights.values()}


if __name__ == "__main__":
    print(battle(KNIGHTS))
