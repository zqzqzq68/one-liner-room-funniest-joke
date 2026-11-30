"""One-liner entry for make.fun's The One-Liner Room bounty.

The program writes a single programmer joke, no longer than 140
characters, to /output/entry.txt. The joke is a fixed string: the
grader runs the program twice and expects byte-identical output, so
nothing here depends on time, randomness, the network, or the
environment. A small validation step enforces the competition gate
(1 to 140 characters of non-whitespace UTF-8 text) before writing.
"""

JOKE = "I told the intern the bug was a feature; now it's in the roadmap and I'm presenting it on Thursday."

MAX_CHARS = 140

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Return the joke unchanged if it passes the competition gate."""
    if not isinstance(text, str):
        raise TypeError("joke must be text")
    if not text.strip():
        raise ValueError("joke must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("joke is %d characters, over the 140 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("joke must fit on one line")
    return text


def main():
    joke = validate(JOKE)
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(joke)
    print("wrote %d characters to %s" % (len(joke), OUTPUT_PATH))


if __name__ == "__main__":
    main()
