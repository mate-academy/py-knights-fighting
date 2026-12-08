from app.models.knight import Knight


class BattleArena:
    @staticmethod
    def fight(first: Knight, second: Knight) -> tuple[Knight, Knight]:
        first_power = first.power
        second_power = second.power

        first.take_damage(second_power)
        second.take_damage(first_power)
        return first, second

    def run_tournament(
        self, pairs: list[tuple[Knight, Knight]]
    ) -> dict[str, int]:
        results: dict[str, int] = {}
        for first, second in pairs:
            self.fight(first, second)
            results[first.name] = first.hp
            results[second.name] = second.hp
        return results
