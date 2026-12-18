"""One Line: The Fridge at Midnight.

Writes a single comic sentence about opening the fridge at midnight
to /output/entry.txt, falling back to ./entry.txt when /output is
not writable.
"""

import os

MAX_LENGTH = 280

LINE = (
    "I open the fridge at midnight 'just to look,' then stand in its "
    "interrogation light eating shredded cheese by the handful like "
    "a raccoon with a mortgage and no respect for plates."
)


def validate_line(line):
    """Check the entry is one sentence within the character limit."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            "entry line is %d characters; limit is %d"
            % (len(line), MAX_LENGTH)
        )
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return line


def output_path():
    """Return /output/entry.txt, creating /output when possible."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry(line):
    """Write the validated line to the output file and return its path."""
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def main():
    line = validate_line(LINE)
    path = write_entry(line)
    print("wrote %d characters to %s" % (len(line), path))
    print(line)


if __name__ == "__main__":
    main()
