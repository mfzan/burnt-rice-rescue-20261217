"""Top Layer Only, Smoke Pulled Out — writes the entry text to /output/entry.txt."""
import os

ENTRY = '1. Scoop only the pale top layer into a clean bowl; never scrape or stir the scorched bottom. 2. Lay a damp cloth or bread slice on top, cover 5 minutes to pull out smoke. 3. Remove it, fluff gently with a fork and 2 drops of oil; serve fluffy, no charred bits.'


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
