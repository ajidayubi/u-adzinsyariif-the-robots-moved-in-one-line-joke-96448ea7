"""One-line joke entry: the robot takeover as a demotion at home.

The doorbell camera meets every courier at every delivery, so it
learns their names, while the homeowner drops to a generic label.
"""
import os
import sys


def build_joke():
    opening = "The robots never stormed in;"
    middle = "my doorbell camera just started greeting couriers by name"
    closing = "and me as 'the other resident'."
    return " ".join([opening, middle, closing])


def validate(joke):
    if not isinstance(joke, str):
        raise ValueError("joke must be text")
    if not 1 <= len(joke) <= 240:
        raise ValueError("joke must be 1-240 chars")
    if not joke.strip():
        raise ValueError("joke must not be whitespace only")
    if joke != joke.strip():
        raise ValueError("joke must not have outer whitespace")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be one line")
    if "  " in joke:
        raise ValueError("joke must not contain a double space")
    if "\t" in joke:
        raise ValueError("joke must not contain a tab")
    joke.encode("utf-8")


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    joke = build_joke()
    validate(joke)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(joke)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != joke:
        raise ValueError("entry.txt does not match the joke")
    print(joke)
    print(f"{len(joke)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
