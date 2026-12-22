"""One packet, one upgrade: the jammy soy egg.

Instant noodles already bring salt, fat, and chew; what they lack is
the glossy richness that makes a ramen bowl feel cooked rather than
assembled. A single egg, timed alongside the noodles and given a
quick soy marinade, supplies exactly that. Halved over the bowl, its
jammy golden yolk loosens into the hot broth and coats every strand,
so one humble addition does the work of a whole restaurant kitchen.
"""

import os
import sys

MAXIMUM_SENTENCE_CHARACTERS = 180
OUTPUT_DIRECTORY = "/output"
OUTPUT_FILENAME = "entry.txt"
REQUIRED_UPGRADE_WORDS = ("egg", "soy", "jammy", "yolk", "broth")


def timing_clause():
    """The practical hook: the egg cooks while the noodles do."""
    return "Boil one egg six minutes beside the noodles"


def marinade_clause():
    """A brief soy soak gives the white savoury, amber depth."""
    return "give it a soy soak"


def reveal_clause():
    """Halving the egg over the bowl is the restaurant moment."""
    return "then halve it over the steaming bowl"


def yolk_payoff_clause():
    """The jammy yolk melting into the broth is the whole point."""
    return "so its jammy golden yolk melts into the broth"


def closing_clause():
    """End on texture and the promise of a proper bowl."""
    return "silky and restaurant-rich"


def assemble_genius_upgrade_sentence():
    """Join the named parts into exactly one flowing sentence."""
    opening = ", ".join((timing_clause(), marinade_clause(), reveal_clause()))
    payoff = f"{yolk_payoff_clause()}, {closing_clause()}"
    return f"{opening} {payoff}."


def validate_sentence(sentence):
    """Raise ValueError unless the sentence obeys every contest rule."""
    if not sentence.strip():
        raise ValueError("the upgrade sentence must not be empty")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("the upgrade sentence must be a single line")
    if len(sentence) > MAXIMUM_SENTENCE_CHARACTERS:
        raise ValueError(
            f"sentence is {len(sentence)} characters; "
            f"the limit is {MAXIMUM_SENTENCE_CHARACTERS}"
        )
    if not sentence.endswith("."):
        raise ValueError("the sentence must end with a full stop")
    if sentence.count(".") != 1:
        raise ValueError("exactly one sentence-ending full stop is allowed")
    if any(mark in sentence for mark in ("!", "?")):
        raise ValueError("no extra sentence-ending punctuation is allowed")
    lowered = sentence.lower()
    missing = [word for word in REQUIRED_UPGRADE_WORDS if word not in lowered]
    if missing:
        raise ValueError(f"missing key upgrade words: {', '.join(missing)}")
    return sentence


def write_entry(sentence):
    """Write the validated sentence to /output/entry.txt."""
    os.makedirs(OUTPUT_DIRECTORY, exist_ok=True)
    destination = os.path.join(OUTPUT_DIRECTORY, OUTPUT_FILENAME)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    return destination


def main():
    sentence = validate_sentence(assemble_genius_upgrade_sentence())
    destination = write_entry(sentence)
    print(sentence)
    print(f"[{len(sentence)} characters -> {destination}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
