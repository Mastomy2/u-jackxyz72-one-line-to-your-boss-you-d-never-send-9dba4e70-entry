"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes the single line (at most 200 characters) to /output/entry.txt,
where the judge compares it head-to-head with the other entries.
"""

import os

LINE = (
    "You made me write my self-assessment, pasted it word-for-word into "
    "your review of me, then rated me 'meets expectations' — "
    "congratulations on meeting yours."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
