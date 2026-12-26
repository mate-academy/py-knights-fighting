from app.config import KNIGHTS
from app.knight import fight_pair, prepare_knight


def battle(knights_config: dict) -> dict:
    for knight in knights_config.values():
        prepare_knight(knight)
    fight_pair(
        knights_config["lancelot"], knights_config["mordred"]
    )
    fight_pair(
        knights_config["arthur"], knights_config["red_knight"]
    )
    return {
        knight["name"]: knight["hp"]
        for knight in knights_config.values()
    }


print(battle(KNIGHTS))
