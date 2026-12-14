import os

ENTRY = 'At 3%, I watched you type "I\'m outside" from your bed, then set me down like evidence.'


def main():
    # One deadpan sentence from the battery that saw the lie typed from bed.
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    assert sum(ENTRY.count(mark) for mark in ".!?") == 1
    output_path = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
