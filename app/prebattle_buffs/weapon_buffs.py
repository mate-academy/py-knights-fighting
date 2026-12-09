class WeaponBuffs:

    @staticmethod
    def apply_weapon(knight : dict) -> None:
        knight["power"] += knight["weapon"]["power"]
