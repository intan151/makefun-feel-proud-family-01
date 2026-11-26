"""Make the AI Judge Feel Proud: A Family Scene — entry program.

Deterministic: writes one fixed warm, funny, heartfelt family scene
(one line, under 280 characters) to /output/entry.txt.
No network, no randomness, no input files.
"""

import os

ENTRY = (
    "Dad still sets a fourth plate for Grandma every Sunday, then eats "
    "her share himself, \"so she knows the food was good,\" while Mum "
    "pretends not to notice the second helping."
)


def _self_check() -> None:
    # Gate self-check (asserts only; does not change output).
    assert ENTRY, "entry must not be empty"
    assert ENTRY.strip(), "entry must not be only white space"
    assert len(ENTRY) <= 280, "entry exceeds 280 characters"
    assert ENTRY.count("\n") <= 1, "entry must be one or two lines"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing space"


def main() -> None:
    _self_check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
