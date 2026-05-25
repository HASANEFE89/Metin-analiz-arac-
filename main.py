import sys
from analyzer import count_words, most_frequent_words, letter_frequency


def read_input(filepath=None):
    if filepath:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    print("Paste your text below. Press Enter then Ctrl+D (or Ctrl+Z on Windows) when done:\n")
    return sys.stdin.read()


def display_results(text):
    print("\n" + "=" * 40)
    print("WORD COUNT")
    print("=" * 40)
    print(f"Total words: {count_words(text)}")

    print("\n" + "=" * 40)
    print("TOP 10 MOST FREQUENT WORDS")
    print("=" * 40)
    for word, count in most_frequent_words(text):
        print(f"  {word:<20} {count}")

    print("\n" + "=" * 40)
    print("LETTER FREQUENCY")
    print("=" * 40)
    for letter, count in letter_frequency(text).items():
        print(f"  {letter}: {count}")

    print("=" * 40 + "\n")


def main():
    filepath = sys.argv[1] if len(sys.argv) > 1 else None
    text = read_input(filepath)

    if not text.strip():
        print("No text provided. Exiting.")
        sys.exit(1)

    display_results(text)


if __name__ == "__main__":
    main()