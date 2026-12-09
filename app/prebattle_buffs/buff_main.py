from app.prebattle_buffs.armour_buffs import ArmourBuffs
from app.prebattle_buffs.weapon_buffs import WeaponBuffs
from app.prebattle_buffs.potion_buffs import PotionBuffs


class BuffMain:

    @staticmethod
    def apply_buffs(knights : dict) -> None:
        for knight in knights.values():
            ArmourBuffs.apply_armour(knight)
            WeaponBuffs.apply_weapon(knight)
            PotionBuffs.apply_potion(knight)
