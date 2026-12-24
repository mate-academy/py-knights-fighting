from app.arena import Battle, prepare_for_battle, register_knights


def battle(knights_config: dict) -> dict:
    knights = register_knights(knights_config)
    prepare_for_battle(knights)

    lancelot_vs_mordred = Battle(knights["lancelot"], knights["mordred"])
    arthur_vs_red_knight = Battle(knights["arthur"], knights["red_knight"])

    for current_battle in [lancelot_vs_mordred, arthur_vs_red_knight]:
        current_battle.fight()

    return {knight.name: knight.hp for knight in knights.values()}
