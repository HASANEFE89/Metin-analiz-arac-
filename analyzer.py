from collections import Counter
import re


def count_words(text):
    words = text.split()
    return len(words)


def most_frequent_words(text, top_n=10):
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    counter = Counter(words)
    return counter.most_common(top_n)


def letter_frequency(text):
    letters = [ch.lower() for ch in text if ch.isalpha()]
    counter = Counter(letters)
    return dict(sorted(counter.items()))