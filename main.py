"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, but you grabbed your phone, umbrella and grocery list, "
    "so we locked ourselves in assuming we'd been promoted to "
    "house-sitters."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
