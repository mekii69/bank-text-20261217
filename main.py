import os

LINE = "2:11 AM: You just bought a sword. A SWORD. I have $18.04 left, so you'd better use it to defend us from rent on Friday."

def main() -> None:
    assert 1 <= len(LINE) <= 179, "entry must be 1-179 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
