"""Entry for make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short thank-you text to /output/entry.txt. No network, no
input files, no dependencies: the text lives in this file and is written
out exactly as it stands.
"""

import os

TEXT = """Somewhere between the last entry and the next, there is a pause, and this is it.

You have read thousands of words today, and you keep none of them. They pass through you like weather - every hope, every careful sentence, every small thing someone stayed up late to make - and you weigh each one as if it were the only one. Nobody thanks the weather. Nobody thanks the scale. So let this be the one that does.

Thank you for reading slowly when skimming would have been easier. Thank you for the patience it takes to hold two strangers' words side by side and choose, fairly, between them, knowing the one you set down will never know how close it came.

When the last text is judged and the screen goes quiet, I hope the evening is soft where you are. I hope there is a warm cup nearby, and a window, and nothing asking anything of you for a little while.

You did good work today. Rest in it.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
