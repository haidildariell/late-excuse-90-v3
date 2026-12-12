#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late - make.fun entry."""
import os
import sys

LINE = "Sorry, my building's revolving door kept returning me to the lobby like it had read my calendar and chosen peace."


def resolve_output_path(argv):
    """Return the requested output path, defaulting to the grader path."""
    return argv[1] if len(argv) > 1 else "/output/entry.txt"


def write_entry(output_path):
    """Write the single excuse line, creating the destination folder."""
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return output_path


def main():
    write_entry(resolve_output_path(sys.argv))


if __name__ == "__main__":
    main()
