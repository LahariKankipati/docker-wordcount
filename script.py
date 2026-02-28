import os
import re
import socket
from collections import Counter

DATA_PATH = "/home/data"
OUTPUT_PATH = "/home/data/output"
RESULT_FILE = os.path.join(OUTPUT_PATH, "result.txt")

def read_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def clean_text(text, split_contractions=False):
    if split_contractions:
        text = re.sub(r"(\w+)'(\w+)", r"\1 \2", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    return text.lower().split()

def word_count(words):
    return len(words)

def top_three(words):
    return Counter(words).most_common(3)

def get_ip():
    hostname = socket.gethostname()
    return socket.gethostbyname(hostname)

def main():
    os.makedirs(OUTPUT_PATH, exist_ok=True)

    file1 = os.path.join(DATA_PATH, "IF.txt")
    file2 = os.path.join(DATA_PATH, "AlwaysRememberUsThisWay.txt")

    text1 = read_file(file1)
    text2 = read_file(file2)

    words1 = clean_text(text1)
    words2 = clean_text(text2, split_contractions=True)

    count1 = word_count(words1)
    count2 = word_count(words2)
    grand_total = count1 + count2

    top1 = top_three(words1)
    top2 = top_three(words2)

    ip = get_ip()

    with open(RESULT_FILE, "w") as f:
        f.write(f"Total words in IF.txt: {count1}\n")
        f.write(f"Total words in AlwaysRememberUsThisWay.txt: {count2}\n")
        f.write(f"Grand total words: {grand_total}\n\n")

        f.write("Top 3 words in IF.txt:\n")
        for word, count in top1:
            f.write(f"{word}: {count}\n")

        f.write("\nTop 3 words in AlwaysRememberUsThisWay.txt:\n")
        for word, count in top2:
            f.write(f"{word}: {count}\n")

        f.write(f"\nContainer IP Address: {ip}\n")

    # Print to console
    with open(RESULT_FILE, "r") as f:
        print(f.read())

if __name__ == "__main__":
    main()