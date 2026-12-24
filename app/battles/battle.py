from app.knights.knight import Knight


class Battle:
    @staticmethod
    def fight(first_knight: Knight, second_knight: Knight) -> dict[str, int]:
        first_stats = Knight.prepare_for_battle(first_knight)
        second_stats = Knight.prepare_for_battle(second_knight)

        first_hp = first_stats["hp"] - (
            second_stats["power"] - first_stats["protection"]
        )
        second_hp = second_stats["hp"] - (
            first_stats["power"] - second_stats["protection"]
        )

        return {
            first_knight.name: max(0, first_hp),
            second_knight.name: max(0, second_hp),
        }
