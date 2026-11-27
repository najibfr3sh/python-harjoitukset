import string
from collections import Counter

def analyze_text(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return

    line_count = len(lines)
    full_text = "".join(lines)

    # Clean punctuation and split into lowercase words
    translator = str.maketrans("", "", string.punctuation)
    clean_words = full_text.translate(translator).lower().split()

    if not clean_words:
        print("The file is empty or contains no words.")
        return

    word_count = len(clean_words)
    most_common_word, frequency = Counter(clean_words).most_common(1)[0]
    longest_word = max(clean_words, key=len)

    print("--- TEXT ANALYSIS ---")
    print(f"Line count:       {line_count}")
    print(f"Word count:       {word_count}")
    print(f"Most common word: '{most_common_word}' ({frequency} times)")
    print(f"Longest word:     '{longest_word}' ({len(longest_word)} characters)")
    print("---------------------")

if __name__ == "__main__":
    analyze_text("teksti.txt")
