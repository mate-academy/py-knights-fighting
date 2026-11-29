from __future__ import annotations

import app.preparation.apply as apply
import app.preparation.fighter as fighter


def battle_two(knight_first: fighter.Knight,
               knight_second: fighter.Knight) -> dict[str, int]:
    list_for_apply = [knight_first, knight_second]
    for element in list_for_apply:
        apply.apply_armour(element)
        apply.apply_weapon(element)
        apply.apply_potion(element)


    knight_first.hp -= knight_second.power - knight_first.protection
    knight_second.hp -= knight_first.power - knight_second.protection
    if knight_first.hp < 0:
        knight_first.hp = 0
    if knight_second.hp < 0:
        knight_second.hp = 0
    return {knight_first.name: knight_first.hp,
            knight_second.name: knight_second.hp}
