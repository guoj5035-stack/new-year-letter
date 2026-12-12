"""Writes a New Year greeting letter from a student to a teacher."""

import os

LETTER = """Dear Ms. Tan,

I am not good at writing cards, so I hope this is okay. I wanted to say thank you properly, not while rushing out of class.

In September I failed the algebra quiz and hid the paper in my bag for two days. On the next one you wrote in red pen: "Show me your working, not just the answer. Wrong working I can help with." I read that a lot. After that I stayed back on Thursdays. You never made me feel slow for asking twice. My marks are still not the best, but I do not hide my papers anymore.

You also noticed when I went quiet in October, and asked if things were alright at home. They were, mostly. It meant a lot that you asked, and not in front of everyone.

For the new year, I hope your voice gets a proper rest (we could hear it going by the last week), and the plant on your desk survives until we are back. I will keep showing my working, even when the answer is wrong.

Happy New Year, Ms. Tan, and thank you.

Your student in the third row,
Wei Jie
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
