import os

ENTRY = "Stop now and I'll tell everyone you woke me on the first ring, and we'll never mention the other four."


LIMIT = 160


def validate(text):
    assert text == text.strip() + "\n"
    assert "\n" not in text.strip()
    assert text.strip().endswith(".")
    assert 1 <= len(text.strip()) <= LIMIT, len(text.strip())
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate(ENTRY + "\n"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
