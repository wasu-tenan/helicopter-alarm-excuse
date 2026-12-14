"""One-line excuse for being late: the helicopter alarm."""

import os

ENTRY = (
    "Sorry I'm late: I snoozed my 6:30 alarm 4 times like a man "
    "with a helicopter, then met every red light on Jalan Sudirman."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
