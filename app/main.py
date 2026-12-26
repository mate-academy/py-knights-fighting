from app.config import KNIGHTS
from app.knight import fight, prepare_knight


def battle(knights_config: dict) -> dict:
    for knight in knights_config.values():
        prepare_knight(knight)
    knights = list(knights_config.values())
    while sum(knight["hp"] > 0 for knight in knights) > 1:
        for attacker in knights:
            if attacker["hp"] <= 0:
                continue
            for defender in knights:
                if defender is not attacker and defender["hp"] > 0:
                    fight(attacker, defender)
    return {
        name: knight["hp"]
        for name, knight in knights_config.items()
    }


print(battle(KNIGHTS))
