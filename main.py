"""Write one deadpan error message for a household Wi-Fi outage."""

import os

MAX_CHARS = 180
MAX_WORDS = 25

MESSAGE = (
    "ERR_CONNECTION_LOST: Wi-Fi is down, so the family has left "
    "their rooms and begun making eye contact."
)


def validated(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("message length out of range")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("message has too many words")
    if "\n" in text or text != text.strip():
        raise ValueError("message must be one unpadded line")
    return text


def main():
    text = validated(MESSAGE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
