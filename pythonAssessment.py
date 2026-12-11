
import re


def count_specific_word(text, search_word):
    """Count how many times a specific word appears in the text."""
    if not search_word:
        return 0

    return text.lower().count(search_word.lower())


def identify_most_common_word(text):
    """Return the most frequently occurring word."""
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    if not words:
        return ""

    word_counts = {}

    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1

    most_common = ""
    highest_count = 0

    for word, count in word_counts.items():
        if count > highest_count:
            most_common = word
            highest_count = count

    return most_common


def calculate_average_word_length(text):
    """Calculate the average length of words in the text."""
    words = re.findall(r"\b[a-zA-Z]+\b", text)

    if not words:
        return 0.0

    total_length = 0

    for word in words:
        total_length += len(word)

    average = total_length / len(words)

    return float(average)


def count_paragraphs(text):
    """Count the number of paragraphs in the text."""
    paragraphs = re.split(r"\n\s*\n", text.strip())

    paragraph_count = 0
    index = 0

    while index < len(paragraphs):
        if paragraphs[index].strip():
            paragraph_count += 1

        index += 1

    return paragraph_count


def count_sentences(text):
    """Count the number of sentences in the text."""
    sentences = re.split(r"[.!?]+", text.strip())

    sentence_count = 0

    for sentence in sentences:
        if sentence.strip():
            sentence_count += 1

    return sentence_count


# Sample text for testing
article = """
Technology is changing the world. Computers make work easier.
Python is a popular programming language.

Technology helps people communicate. Python is easy to learn.
"""

# Display the text analysis results
print("Specific word count:", count_specific_word(article, "Python"))
print("Most common word:", identify_most_common_word(article))
print("Average word length:", calculate_average_word_length(article))
print("Number of paragraphs:", count_paragraphs(article))
print("Number of sentences:", count_sentences(article))
