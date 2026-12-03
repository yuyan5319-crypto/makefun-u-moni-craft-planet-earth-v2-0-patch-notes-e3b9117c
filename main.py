"""Write one patch note for Planet Earth v2.0 to /output/entry.txt.

The note is fixed and deterministic: no input, no network, no randomness.
"""

ENTRY = (
    "Known issue: the Sun sets at 4pm in winter. "
    "Root cause: Earth is tilted 23.4\u00b0. "
    "Fix: none planned \u2014 the tilt is load-bearing."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
