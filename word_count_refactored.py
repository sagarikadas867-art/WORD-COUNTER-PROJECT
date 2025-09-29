# word_count_refactored.py
from collections import Counter   # built-in fast counter

def count_words(filename):
    # Open file safely
    with open(filename, "r", encoding="utf-8") as f:
        data = f.read().lower()   # convert to lowercase (better)

    words = data.split()          # split by any whitespace
    word_counts = Counter(words)  # optimized counting

    for word, count in word_counts.items():
        print(f"{word}: {count}")

count_words("sample.txt")
