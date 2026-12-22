from app.knight import Knight

MATCHUPS = (
    ("lancelot", "mordred"),
    ("arthur", "red_knight"),
)


def duel(first: Knight, second: Knight) -> None:
    """Both knights strike each other once, at the same time."""
    first.take_hit(second.power)
    second.take_hit(first.power)
