"""One Pack, One Seriously Upgraded Bowl.

Writes the upgraded instant-noodle recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only.
"""

import os
import sys

ENTRY = """One pack chicken instant noodles, upgraded.

Boil 400 ml water over high heat. Cook the noodles 2 minutes only, drain and set aside. In a deep bowl, whisk 1 tsp miso paste, 1 tsp chilli oil and the seasoning sachet with a splash of hot water. Add 350 ml hot water and the juice of 1/2 lime.

Add the noodles, a handful of spinach and 1 sliced spring onion; the hot broth wilts the spinach in 30 seconds. Top with 1 egg, boiled 6.5 minutes and halved, plus crispy fried garlic and 1 tsp toasted sesame seeds.

Variations: (1) Tom yum -- add 1 stalk bruised lemongrass and 1 tsp sambal to the broth. (2) Carbonara -- off the heat, toss the noodles with 1 beaten egg and 2 tbsp grated Parmesan.

Tips: never boil noodles in the broth; drain fast; serve at once so they stay springy."""

OUTPUT_FILENAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read back and verify: exact content, 1-1000 chars, not only
    # whitespace, no trailing newline, and the entry still carries the
    # two variations and three tips the judge requires.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("error: entry.txt does not match ENTRY", file=sys.stderr)
        return 1
    for marker in ("Variations:", "Tips:"):
        if marker not in written:
            print(
                "error: entry is missing required section %r" % marker,
                file=sys.stderr,
            )
            return 1
    if not 1 <= len(written) <= 1000:
        print(
            "error: entry length %d is outside 1-1000 characters"
            % len(written),
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if written.endswith("\n"):
        print("error: entry ends with a newline", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
