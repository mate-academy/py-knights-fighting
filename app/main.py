from app.config import KNIGHTS
from app.knight import fight, prepare_knight


def battle(knights_config: list) -> dict:
    for knight in knights_config:
        prepare_knight(knight)
    while sum(knight["hp"] > 0 for knight in knights_config) > 1:
        for attacker in knights_config:
            if attacker["hp"] <= 0:
                continue
            for defender in knights_config:
                if defender is not attacker and defender["hp"] > 0:
                    fight(attacker, defender)
    return {
        knight["name"]: knight["hp"] for knight in knights_config
    }


print(battle(KNIGHTS))
