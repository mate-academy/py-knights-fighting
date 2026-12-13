from app.fighting.battle import fight
from app.fighting.knights import Knight
from app.fighting.knights_config import KNIGHTS


def battle(knights_config: dict) -> dict:
    lancelot = Knight(
        knights_config["lancelot"]["name"],
        knights_config["lancelot"]["power"],
        knights_config["lancelot"]["hp"],
        knights_config["lancelot"]["armour"],
        knights_config["lancelot"]["weapon"],
        knights_config["lancelot"]["potion"],
    )
    arthur = Knight(
        knights_config["arthur"]["name"],
        knights_config["arthur"]["power"],
        knights_config["arthur"]["hp"],
        knights_config["arthur"]["armour"],
        knights_config["arthur"]["weapon"],
        knights_config["arthur"]["potion"],
    )
    mordred = Knight(
        knights_config["mordred"]["name"],
        knights_config["mordred"]["power"],
        knights_config["mordred"]["hp"],
        knights_config["mordred"]["armour"],
        knights_config["mordred"]["weapon"],
        knights_config["mordred"]["potion"],
    )
    red_knight = Knight(
        knights_config["red_knight"]["name"],
        knights_config["red_knight"]["power"],
        knights_config["red_knight"]["hp"],
        knights_config["red_knight"]["armour"],
        knights_config["red_knight"]["weapon"],
        knights_config["red_knight"]["potion"],
    )
    print("The match is about to begin, all contestants prepare for battle!")
    lancelot.prepare_for_battle()
    arthur.prepare_for_battle()
    mordred.prepare_for_battle()
    red_knight.prepare_for_battle()
    print("Round 1. Lancelot vs Mordred")
    fight1 = fight(lancelot, mordred)
    print("Round 2. Arthur vs Red Knight")
    fight2 = fight(arthur, red_knight)
    return {**fight1, **fight2}


if __name__ == "__main__":
    print(battle(KNIGHTS))
