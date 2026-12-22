"""One Line: The Christmas Tree's Complaint on Christmas Morning."""

TEXT = "It's Christmas morning, I'm shedding from stress, and you still jammed a star on my head and let the cat use me as a ladder — happy holidays to you too."


def main() -> None:
    assert "\n" not in TEXT
    assert len(TEXT) <= 200
    print(TEXT)
    print(len(TEXT))
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
