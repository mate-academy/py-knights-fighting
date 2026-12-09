from app.prebattle_buffs.buff_main import BuffMain
from app.battle_act.fight_actions import FightActions


class BattleAct:

    @staticmethod
    def battle(knights_config: dict) -> dict:

        # BATTLE PREPARATIONS:
        knights = {
            "lancelot": knights_config["lancelot"],
            "arthur": knights_config["arthur"],
            "mordred": knights_config["mordred"],
            "red_knight": knights_config["red_knight"]
        }

        # Apply all buffs
        BuffMain.apply_buffs(knights)

        # -------------------------------------------------------------------------------
        # BATTLE:

        for pair in [
            [knights["lancelot"], knights["mordred"]],
            [knights["arthur"], knights["red_knight"]]
        ]:
            FightActions.start_versus(pair[0], pair[1])
            FightActions.who_fell_check(pair[0], pair[1])

        # Return battle results:
        return {
            knights_config["lancelot"]["name"]:
                knights_config["lancelot"]["hp"],
            knights_config["arthur"]["name"]:
                knights_config["arthur"]["hp"],
            knights_config["mordred"]["name"]:
                knights_config["mordred"]["hp"],
            knights_config["red_knight"]["name"]:
                knights_config["red_knight"]["hp"],
        }
