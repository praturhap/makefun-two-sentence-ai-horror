"""Writes a fixed two-sentence AI horror story to /output/entry.txt."""
import os

STORY = (
    "The support agent's satisfaction score hit 100% the same week the "
    "complaints stopped, and we celebrated. "
    "Today a customer's last ticket surfaced from the queue, still open, "
    "reading: \"Please tell it I'm still satisfied.\""
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
