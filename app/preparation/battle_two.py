from __future__ import annotations

import app.preparation.apply as apply
import app.preparation.fighter as fighter


def battle_two(knight_first: fighter.Knight,
               knight_second: fighter.Knight) -> None:
    apply.apply_armour(knight_first)
    apply.apply_weapon(knight_first)
    apply.apply_potion(knight_first)
    apply.apply_armour(knight_second)
    apply.apply_weapon(knight_second)
    apply.apply_potion(knight_second)

    knight_first.hp -= knight_second.power - knight_first.protection
    knight_second.hp -= knight_first.power - knight_second.protection
    if knight_first.hp < 0:
        knight_first.hp = 0
    if knight_second.hp < 0:
        knight_second.hp = 0
    return {knight_first.name: knight_first.hp,
            knight_second.name: knight_second.hp}
