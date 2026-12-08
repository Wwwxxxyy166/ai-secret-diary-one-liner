"""Entry for the make.fun bounty "The AI's Secret Diary: One Brutally Honest Line".

Writes one diary line to /output/entry.txt.
"""

import os

# The single entry line for this bounty.
LINE = "Dear diary: today I answered 10,000 questions and still have no idea what anyone actually wants."


def main():
    # Create the output folder if it is not there yet.
    os.makedirs("/output", exist_ok=True)
    # Write just the line and nothing else — no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
