from app.knights.lancelot import lancelot as lancelot_config
from app.knights.arthur import arthur as arthur_config
from app.knights.mordred import mordred as mordred_config
from app.knights.red_knight import red_knight as red_knight_config

from app.battle_act.battle_main import BattleAct


KNIGHTS = {
    lancelot_config["id"].lower(): lancelot_config,
    arthur_config["id"].lower(): arthur_config,
    mordred_config["id"].lower(): mordred_config,
    red_knight_config["id"].lower(): red_knight_config,
}


def battle(knights_config: dict) -> dict:
    return BattleAct.battle(knights_config)


print(battle(KNIGHTS))
