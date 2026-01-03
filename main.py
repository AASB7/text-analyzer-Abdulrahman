"""
Text Analyzer - Analyzes text and returns statistics
"""

import re
import string
from collections import Counter


def analyze_text(text):
    """
    Analyzes a text string and returns statistics.
    
    Args:
        text (str): The text to analyze
        
    Returns:
        dict: A dictionary containing:
            - word_count: Total number of words
            - sentence_count: Total number of sentences
            - top_10_words: List of tuples (word, frequency) for top 10 most frequent words
    """
    if not text or not text.strip():
        return {
            "word_count": 0,
            "sentence_count": 0,
            "top_10_words": []
        }
    
    # Word count - remove punctuation and split by whitespace
    # Convert to lowercase for consistent counting
    text_lower = text.lower()
    
    # Remove punctuation from text for word counting
    translator = str.maketrans('', '', string.punctuation)
    clean_text = text_lower.translate(translator)
    
    # Split into words and filter out empty strings
    words = [word for word in clean_text.split() if word]
    word_count = len(words)
    
    # Sentence count - count sentences ending with . ! or ?
    # Use regex to find sentence-ending punctuation
    sentences = re.split(r'[.!?]+', text)
    # Filter out empty sentences
    sentences = [s.strip() for s in sentences if s.strip()]
    sentence_count = len(sentences)
    
    # Top 10 most frequent words
    word_freq = Counter(words)
    top_10_words = word_freq.most_common(10)
    
    return {
        "word_count": word_count,
        "sentence_count": sentence_count,
        "top_10_words": top_10_words
    }


def format_results(stats):
    """
    Formats the analysis results for display.
    
    Args:
        stats (dict): The statistics dictionary from analyze_text
        
    Returns:
        str: Formatted string representation of the results
    """
    output = []
    output.append("=" * 50)
    output.append("TEXT ANALYSIS RESULTS")
    output.append("=" * 50)
    output.append(f"\nWord Count: {stats['word_count']}")
    output.append(f"Sentence Count: {stats['sentence_count']}")
    output.append("\nTop 10 Most Frequent Words:")
    output.append("-" * 30)
    
    for i, (word, freq) in enumerate(stats['top_10_words'], 1):
        output.append(f"  {i:2}. '{word}' - {freq} occurrence(s)")
    
    if not stats['top_10_words']:
        output.append("  No words found.")
    
    output.append("=" * 50)
    
    return "\n".join(output)


def analyze_file(filepath):
    """
    Reads a text file and analyzes its contents.
    
    Args:
        filepath (str): Path to the text file
        
    Returns:
        dict: Analysis statistics
    """
    with open(filepath, 'r', encoding='utf-8') as file:
        text = file.read()
    return analyze_text(text)


def main():
    """Main function to demonstrate the text analyzer."""
    # Try to read from sample_text.txt
    try:
        print("Reading from 'sample_text.txt'...\n")
        stats = analyze_file('sample_text.txt')
        print(format_results(stats))
    except FileNotFoundError:
        print("Error: 'sample_text.txt' not found.")
        print("Please create a 'sample_text.txt' file or provide text directly.\n")
        
        # Demo with sample text
        demo_text = """
        Python is a versatile programming language. Python is easy to learn.
        Many developers love Python for its simplicity. Do you use Python?
        Python can be used for web development, data science, and automation.
        """
        print("Running demo with sample text...\n")
        stats = analyze_text(demo_text)
        print(format_results(stats))


if __name__ == "__main__":
    main()
