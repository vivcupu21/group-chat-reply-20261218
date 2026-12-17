"""Write the one group-chat reply that ends the argument.

The reply text lives in entry.txt beside this file; the program copies it
verbatim into the output directory the grader provides.
"""

import os


def check_reply(text):
    """Refuse to ship a reply that would fail the competition gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry.txt is only white space")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry.txt must be 1 to 280 characters")
    if len(stripped.split()) > 25:
        raise ValueError("the reply must be 25 words or fewer")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    with open(source, "rb") as handle:
        payload = handle.read()
    check_reply(payload.decode("utf-8"))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Write the stored bytes exactly, via a temp file in the output
    # directory, so a rerun can never leave a half-written entry behind.
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "wb") as handle:
        handle.write(payload)
    os.replace(temp_path, os.path.join(output_dir, "entry.txt"))


if __name__ == "__main__":
    main()
