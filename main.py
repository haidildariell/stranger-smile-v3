import os

PARTS = [
    "You stopped mid-jog to pick up that pigeon feather",
    "off the sidewalk and carried it to the grass",
    "like you were returning something it had dropped.",
]

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def build_sentence():
    return " ".join(PARTS)


def validate(sentence):
    length = len(sentence.encode("utf-8"))
    if not MIN_CHARS <= length <= MAX_CHARS:
        raise SystemExit("entry length out of range: %d" % length)
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    return sentence


def main():
    sentence = validate(build_sentence())
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(sentence)


if __name__ == "__main__":
    main()
