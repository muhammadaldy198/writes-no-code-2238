"""Write the coding-labor call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: one AI "
    "coding tool reached $4B in revenue; Bitcoin writes no code."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    # Software writing software on one side, silence on the other.
    code_dir = os.path.dirname(OUTPUT)
    os.makedirs(code_dir, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
