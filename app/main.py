from app.arena import MATCHUPS, duel
from app.config import KNIGHTS
from app.knight import Knight


def battle(knights_config: dict) -> dict[str, int]:
    """Run the tournament and return the remaining hp of every knight."""
    knights = {
        key: Knight.from_config(config)
        for key, config in knights_config.items()
    }

    for first_key, second_key in MATCHUPS:
        duel(knights[first_key], knights[second_key])

    return {knight.name: knight.hp for knight in knights.values()}


if __name__ == "__main__":
    print(battle(KNIGHTS))
