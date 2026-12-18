"""Write one late-for-work text message to /output/entry.txt."""

import os

TEXT = (
    "Sorry — woke up two hours late. I dreamed I was at my desk and "
    "dream-me handled the meeting. Running in now, coffee's on me."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180
    assert len(TEXT.split()) <= 25
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
