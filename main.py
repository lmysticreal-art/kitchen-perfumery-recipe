"""Kitchen Perfumery: inspired-by La Vie Est Belle recipe entry for make.fun.

Writes one short DIY perfume recipe (790 of 800 gate characters) built only
from the public notes, with every ingredient in grams, to /output/entry.txt.
"""
import os
import re

ENTRY = """Belle Kitchen No.1 (inspired-by La Vie Est Belle, 33.0g).
24.0g 40% vodka. Top: 1.5g crushed dried blackcurrants, 1.5g chopped dried pear. Heart: 0.5g violet (powdery iris), 1.0g jasmine, 1.0g orange-blossom water. Base: 1.0g hazelnut extract + 0.5g brown sugar (praline), 1.0g vanilla extract, 0.5g crushed cacao nibs (patchouli earth), 0.5g almond extract (tonka).
Jar vodka, fruit, flowers, cacao, sugar (100ml), dark at 21°C, 14 days, shake 10s daily. Strain with coffee filter, rest 24h, decant off sediment, stir in blossom water + extracts, funnel to 30ml spray, rest 48h, label + date. Wear 2 chest sprays: pear top, jasmine heart, praline-vanilla by lunch. Reject if sour, cloudy, or gritty.
Patch test 1 spray inner elbow, wait 24h; skip broken skin; stop if it itches or reddens."""


def validate(text):
    """Gate + recipe checks: 1-800 chars, grams add to 33.0, patch test last."""
    assert 1 <= len(text) <= 800, len(text)
    assert "/" not in text, "slash choice found"
    grams = [float(g) for g in re.findall(r"(\d+\.\d)g", text)]
    assert abs(sum(grams[1:]) - grams[0]) < 1e-9, grams
    assert text.rstrip().endswith("reddens."), "patch-test note must end entry"
    for note in ("blackcurrants", "pear", "iris", "jasmine", "orange-blossom",
                 "praline", "vanilla", "patchouli", "tonka"):
        assert note in text, note
    return True


def write_entry(path="/output/entry.txt"):
    os.umask(0o022)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    validate(ENTRY)
    print(write_entry())
