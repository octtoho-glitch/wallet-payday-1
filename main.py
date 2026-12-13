# wallet-payday-1: one honest line, told by the wallet itself.
# The count is the joke's spine: nine rich hours, then $84 of team
# sushi and a $39 game that was already sitting in the library.
# The closer demotes the wallet to a leather case for a loyalty
# card, so the final image reframes every dollar that came before.
# Deterministic, standard library only, one line to the output file.
# Revised after a local run: split the line across three string
# parts so the entry text stays readable at a glance in review.

import os

LINE = (
    "I was rich for nine hours. Then came $84 of 'team sushi,' "
    "a $39 game you already owned, and now I'm just the leather "
    "case for a loyalty card."
)


def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
