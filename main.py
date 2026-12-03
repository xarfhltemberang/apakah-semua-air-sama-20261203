"""Write the one-line entry for 'Apakah semua air sama?'."""
import os

ENTRY = (
    "Tidak: rumusnya sama-sama H2O, tapi air laut bikin haus, "
    "air mata bikin lega, air galon bikin rebutan siapa yang angkat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
