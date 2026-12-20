"""Entry: the funniest text a dog would send its owner (one line, <=160 chars)."""

import os

LINE = (
    "You said 'car ride.' The vet said 'just a temperature check.' "
    "We need to talk about trust — also, I peed in your shoe."
)


def main() -> None:
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
