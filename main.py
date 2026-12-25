import os

ENTRY = (
    "I am the family robot. 08:47 Christmas morning: "
    "scan flagged the last mince pie as Class-C anomaly. "
    "Sample size: one pie — the lot. "
    "I neutralised it. Sorry."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    expected = 140 <= len(ENTRY) <= 158
    assert expected, "entry text outside 140-158 character limit"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
