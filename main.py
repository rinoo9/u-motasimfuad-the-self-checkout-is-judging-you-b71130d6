"""One funny line in the voice of a smug self-checkout machine.

Writes exactly one line of UTF-8 text (1-200 characters, single line)
to /output/entry.txt. Deterministic: no input, no randomness, no network.
"""

LINE = "Unexpected item in the bagging area: your dignity. Please remove it before I call a human to witness this."


def main():
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == LINE, "read-back mismatch"


if __name__ == "__main__":
    main()
