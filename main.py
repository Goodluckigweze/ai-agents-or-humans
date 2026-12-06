#!/usr/bin/env python3
"""One line for make.fun: AI Agents or Humans - Who Earns More by 2027?

Writes a single line (under 280 characters) to /output/entry.txt.
Stdlib only, no network, deterministic: the same line every run.
"""
import os

LINE = (
    "Agents earn more by 2027: one support agent already works all 168 hours "
    "of the week, clearing tickets at three cents each, while the human beside "
    "it clocks 40 hours and asks for a raise."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
