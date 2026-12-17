"""Write a prompt-engineer job explained to grandma as writing polite recipe cards for a robot chef that adds pineapple anyway, to /output/entry.txt."""

import os

ENTRY = 'Grandma, as a prompt engineer I write very polite recipe cards for a robot chef, then argue when it adds pineapple anyway.'


def main(output_path="/output/entry.txt"):
    assert ENTRY.strip(), "entry must not be empty"
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
