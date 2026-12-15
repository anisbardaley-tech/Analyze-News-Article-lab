import re
from collections import Counter


def count_specific_word(text, search_word):
    """Return how many times search_word appears in text (whole words, case-insensitive)."""
    search_word = search_word.strip()
    if not search_word:
        return 0
    pattern = r"\b" + re.escape(search_word.lower()) + r"\b"
    return len(re.findall(pattern, text.lower()))


def identify_most_common_word(text):
    """Return the most frequently used word in text (case-insensitive), or None if there are no words."""
    words = re.findall(r"[a-z]+(?:'[a-z]+)?", text.lower())
    if not words:
        return None
    counts = Counter(words)
    most_common_word = None
    highest_count = 0
    for word in words:
        if counts[word] > highest_count:
            most_common_word = word
            highest_count = counts[word]
    return most_common_word


def calculate_average_word_length(text):
    """Return the average length of the words in text as a float."""
    words = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", text)
    if not words:
        return 0.0
    total_length = sum(len(word) for word in words)
    return total_length / len(words)


def count_paragraphs(text):
    """Return the number of paragraphs, where paragraphs are separated by blank lines."""
    paragraphs = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    return len(paragraphs)


def count_sentences(text):
    """Return the number of sentences, where sentences end with . ! or ?."""
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    return len(sentences)


def load_article(path):
    """Read and return the contents of a text file."""
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def get_article_text():
    """Load the article from a file path, or let the user paste it in."""
    path = input("Enter the path to the article file (or press Enter to paste text): ").strip()

    if path:
        try:
            return load_article(path)
        except FileNotFoundError:
            print("File not found.")
            return ""

    print("Paste the article below, then type END on its own line:")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines)


def main():
    article = get_article_text()

    if not article.strip():
        print("No text to analyze. Exiting.")
        return

    while True:
        print("\n--- News Article Analyzer ---")
        print("1. Count a specific word")
        print("2. Identify the most common word")
        print("3. Calculate average word length")
        print("4. Count paragraphs")
        print("5. Count sentences")
        print("6. Run all analyses")
        print("0. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            word = input("Enter the word to search for: ").strip()
            if not word:
                print("Please enter a word to search for.")
            else:
                count = count_specific_word(article, word)
                print(f"'{word}' appears {count} time(s).")
        elif choice == "2":
            print(f"Most common word: '{identify_most_common_word(article)}'")
        elif choice == "3":
            print(f"Average word length: {calculate_average_word_length(article):.2f}")
        elif choice == "4":
            print(f"Number of paragraphs: {count_paragraphs(article)}")
        elif choice == "5":
            print(f"Number of sentences: {count_sentences(article)}")
        elif choice == "6":
            results = [
                ("Most common word", identify_most_common_word(article)),
                ("Average word length", f"{calculate_average_word_length(article):.2f}"),
                ("Paragraphs", count_paragraphs(article)),
                ("Sentences", count_sentences(article)),
            ]
            for label, value in results:
                print(f"{label}: {value}")
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()