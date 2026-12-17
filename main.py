"""Top Layer Only, Smoke Pulled Out — writes the entry text to /output/entry.txt."""
import os

ENTRY = '1. Scoop the pale top layer into a clean bowl; never scrape the scorched bottom. 2. Lay a damp cloth on top and cover 5 minutes to absorb smoke. 3. Remove it and fluff with a fork; serve with no charred bits.'


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
