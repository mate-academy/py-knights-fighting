from app.models.knight import Knight


def prepare_knight(knight: Knight) -> None:
    knight.protection = sum(
        armour.protection for armour in knight.armour
    )

    knight.power += knight.weapon.power

    if knight.potion is not None:
        for stat, value in knight.potion.effect.items():
            setattr(
                knight,
                stat,
                getattr(knight, stat) + value,
            )
