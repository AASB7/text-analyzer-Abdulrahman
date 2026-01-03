# Text Analyzer

A Python tool that analyzes text and returns useful statistics including word count, sentence count, and the top 10 most frequent words.

## Features

- **Word Count**: Counts the total number of words in the text
- **Sentence Count**: Counts the total number of sentences (based on `.`, `!`, `?` punctuation)
- **Top 10 Most Frequent Words**: Identifies the most commonly used words, ignoring punctuation

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/AASB7/text-analyzer-Abdulrahman.git
   cd text-analyzer-Abdulrahman
   ```

2. (Optional) Create a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

### Using the provided sample text:

```bash
python main.py
```

### Using your own text file:

Replace the contents of `sample_text.txt` with your own text, then run:

```bash
python main.py
```

### Using as a module:

```python
from main import analyze_text, format_results

text = "Your text goes here. Add multiple sentences!"
stats = analyze_text(text)
print(format_results(stats))

# Or access the stats directly:
print(f"Words: {stats['word_count']}")
print(f"Sentences: {stats['sentence_count']}")
print(f"Top words: {stats['top_10_words']}")
```

## Example Output

```
Reading from 'sample_text.txt'...

==================================================
TEXT ANALYSIS RESULTS
==================================================

Word Count: 181
Sentence Count: 34

Top 10 Most Frequent Words:
------------------------------
   1. 'and' - 9 occurrence(s)
   2. 'ai' - 6 occurrence(s)
   3. 'we' - 6 occurrence(s)
   4. 'repeat' - 5 occurrence(s)
   5. 'is' - 4 occurrence(s)
   6. 'are' - 4 occurrence(s)
   7. 'to' - 2 occurrence(s)
   8. '2026' - 2 occurrence(s)
   9. 'ship' - 2 occurrence(s)
  10. 'test' - 2 occurrence(s)
==================================================
```

## Project Structure

```
text-analyzer/
├── main.py           # Main Python script with analyze_text function
├── sample_text.txt   # Sample text file for testing
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## Functions

### `analyze_text(text)`

Analyzes a text string and returns a dictionary with:

- `word_count`: Total number of words
- `sentence_count`: Total number of sentences
- `top_10_words`: List of tuples containing (word, frequency)

### `analyze_file(filepath)`

Reads a text file and returns analysis statistics.

### `format_results(stats)`

Formats the statistics dictionary into a readable string output.

