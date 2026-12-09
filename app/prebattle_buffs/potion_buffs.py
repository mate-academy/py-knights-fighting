class PotionBuffs:

    @staticmethod
    def apply_potion(knight : dict) -> None:
        if knight["potion"] is not None:
            for effect in knight["potion"]["effect"]:
                knight[effect] += knight["potion"]["effect"][effect]
