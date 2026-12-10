"""Write one single-line joke about robots taking over everyday life.

Prose plan: the takeover is not an invasion but a demotion at home.
A doorbell camera, a gadget met on every delivery, learns the
couriers' names while its owner slips to a generic label. The turn
is that quiet change of status, told deadpan in one sentence.
"""

import os

SETUP = "The robots never stormed in; my doorbell camera just started"
MIDDLE = "greeting couriers by name and me as"
PUNCHLINE = "'the other resident'."


def build_joke():
    return " ".join((SETUP, MIDDLE, PUNCHLINE))


def validate(joke):
    if not 1 <= len(joke) <= 240:
        raise ValueError("joke must be 1 to 240 characters")
    if not joke.strip():
        raise ValueError("joke must not be only whitespace")
    if joke != joke.strip():
        raise ValueError("joke must not have outer whitespace")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if "  " in joke:
        raise ValueError("joke must not contain double spaces")
    if "\t" in joke:
        raise ValueError("joke must not contain tabs")
    return joke


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    joke = validate(build_joke())
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(joke)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != joke:
        raise RuntimeError("written entry does not match the joke")
    print(joke)
    print(len(joke), "characters written to", path)


if __name__ == "__main__":
    main()
