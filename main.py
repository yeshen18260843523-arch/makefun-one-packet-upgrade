"""One packet, one upgrade: the thirty-second restaurant trick.

Instant noodles do not need more ingredients, they need one technique.
Off the heat, a raw yolk whisked into hot broth turns thin and salty
into silky and rich, while chili crisp brings the fire and scallions
fake the freshness a restaurant would charge for. This script plates
that sentence and checks it fits the contest limit.
"""

TECHNIQUE = "Whisk a spoon of chili crisp and a raw egg yolk into the hot broth off the heat"
FINISH = "then shower it with scallions"
PAYOFF = "silky, fiery, restaurant-rich in thirty seconds."

LIMIT = 180


def plate_the_upgrade():
    return f"{TECHNIQUE}, {FINISH} — {PAYOFF}"


def guard_the_bowl(sentence):
    """Reject anything that is not one line, in limit, and yolk-led."""
    if len(sentence) > LIMIT:
        raise ValueError(f"{len(sentence)} characters exceeds the {LIMIT} cap")
    if "egg yolk" not in sentence:
        raise ValueError("without the yolk there is no upgrade, only soup")
    if sentence.strip() != sentence or "\n" in sentence:
        raise ValueError("serve exactly one clean line")
    if "off the heat" not in sentence:
        raise ValueError("yolk on the heat scrambles; the trick dies")
    if "chili crisp" not in sentence:
        raise ValueError("silky without fiery is only half the upgrade")
    return sentence


def serve(sentence):
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as bowl:
        bowl.write(sentence)


if __name__ == "__main__":
    serve(guard_the_bowl(plate_the_upgrade()))
