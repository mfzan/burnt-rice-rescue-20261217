"""Top Layer Only, Smoke Pulled Out — a three-step burnt-rice rescue: lift only the pale top layer, draw the smoke out with a damp cloth or bread, then fluff with a fork and two drops of oil. Writes ENTRY verbatim to /output/entry.txt."""
import os

ENTRY = '1. Scoop only the pale top layer into a clean bowl; never scrape or stir the scorched bottom. 2. Lay a damp cloth or bread slice on top, cover 5 minutes to pull out smoke. 3. Remove it, fluff gently with a fork and 2 drops of oil; serve fluffy, no charred bits.'


def main():
    assert ENTRY.strip(), "entry must not be empty"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
