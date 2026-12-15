# Analyze-News-Article-lab
# News Article Text Analyzer

A Python command-line tool that performs basic text analysis on a news article. It counts specific words, finds the most common word, calculates average word length, and counts paragraphs and sentences.

## Features

- **Count a specific word**: Counts whole-word, case-insensitive occurrences of a word you choose.
- **Identify the most common word**: Returns the word that appears most often.
- **Calculate average word length**: Returns the mean length of all words as a float.
- **Count paragraphs**: Counts blocks of text separated by blank lines.
- **Count sentences**: Counts sentences ending in `.`, `!`, or `?`.
- **Run all analyses**: Shows every result at once.

## Requirements

- Python 3.6 or later
- No third-party packages required (uses only the standard library: `re` and `collections`)

## Installation

1. Clone or download this repository.
2. Confirm Python is installed:

   ```bash
   python --version
   ```

## Usage

Run the script from the project folder:

```bash
python lib/pythonAssessment.py
```

When the program starts, it asks for an article:

- **Option 1:** Enter the path to a plain text file (`.txt`).
- **Option 2:** Press Enter, then paste the article and type `END` on its own line.

To use a Google Doc, open it and choose **File > Download > Plain text (.txt)**, then provide the downloaded file's path.

After the article loads, choose an option from the menu:

```
--- News Article Analyzer ---
1. Count a specific word
2. Identify the most common word
3. Calculate average word length
4. Count paragraphs
5. Count sentences
6. Run all analyses
0. Quit
```

## Functions

The module exposes these functions, which can be imported and tested independently:

| Function | Input | Returns |
|---|---|---|
| `count_specific_word(text, search_word)` | string, string | `int` |
| `identify_most_common_word(text)` | string | `str` or `None` if no words |
| `calculate_average_word_length(text)` | string | `float` |
| `count_paragraphs(text)` | string | `int` |
| `count_sentences(text)` | string | `int` |

Example:

```python
from pythonAssessment import count_specific_word

text = "The cat sat. The cat ran."
print(count_specific_word(text, "cat"))  # 2
```

## Design Notes and Limitations

- **Whole-word matching:** `count_specific_word` does not count "cat" inside "category".
- **Contractions:** Words like "don't" are counted as one word.
- **Hyphenated words:** Hyphens split a word into separate words.
- **Stop words:** `identify_most_common_word` does not filter common words such as "the" or "a", so these often appear as the result.
- **Abbreviations:** Sentence counting treats abbreviations such as "Dr." or "U.S." as sentence endings, which can inflate the count.

## Project Structure

```
.
├── Pipfile
├── Pipfile.lock
├── README.md
└── lib/
    ├── conftest.py           # Pytest fixtures/config for tests
    ├── newsarticle_test.py   # Pytest tests
    └── pythonAssessment.py   # Main script with analysis functions and menu
```

## Testing

Import the functions in a test file or interactive session to check results against known text. The `if __name__ == "__main__":` guard lets you import the module without starting the menu.

## License

Add your license here, or remove this section if the project is not licensed.