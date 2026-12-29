"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "We're sorry, but you grabbed your phone, your umbrella and the "
    "grocery list this morning, so we locked ourselves in assuming "
    "we had finally been promoted to house-sitters."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
