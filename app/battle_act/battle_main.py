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

        # 1 Lancelot vs Mordred:
        FightActions.start_versus(knights["lancelot"], knights["mordred"])

        # check if someone fell in the last battle
        FightActions.who_fell_check(knights["lancelot"], knights["mordred"])

        # 2 Arthur vs Red Knight:
        FightActions.start_versus(knights["arthur"], knights["red_knight"])

        # check if someone fell in the last battle
        FightActions.who_fell_check(knights["arthur"], knights["red_knight"])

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
