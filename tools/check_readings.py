"""List rare Hán–reading pairs that may be OCR errors. Each hit needs a scan check.

The corpus supplies the usual reading of each character. A rare reading may also be
a valid variant, such as 比/tị, or a mismatch printed in the book.
"""
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOKS = ("VPO_01", "VPO_02", "VPO_03")
TONES = "\u0300\u0301\u0303\u0309\u0323"


def syllable(text):
    """Ignore tone placement and i/y spelling, keep the tone itself."""
    text = unicodedata.normalize("NFD", text.lower())
    tone = "".join(c for c in text if c in TONES)
    return "".join(c for c in text if c not in TONES).replace("y", "i") + tone


def pairs():
    for book in BOOKS:
        path = ROOT / f"CV04_{book}/04_dong_hang/{book}_parallel.tsv"
        for n, line in enumerate(path.read_text(encoding="utf8").splitlines(), 1):
            han, reading = line.split("\t")[:2]
            chars = re.findall(r"[\u3400-\u9fff\uf900-\ufaff\U00020000-\U0003ffff]", han)
            words = re.findall(r"[^\W\d_]+", reading)
            if len(chars) == len(words):
                yield from ((book, n, c, w) for c, w in zip(chars, words))


def main():
    data = list(pairs())
    counts = defaultdict(Counter)
    for _, _, char, word in data:
        counts[char][syllable(word)] += 1
    print("book\tline\thán\tâm\tâm thường gặp\tsố lần")
    for book, n, char, word in data:
        total, seen = sum(counts[char].values()), counts[char][syllable(word)]
        if total >= 4 and seen <= 2 and seen / total < .2:
            usual, _ = counts[char].most_common(1)[0]
            print(book, n, char, word, unicodedata.normalize("NFC", usual), f"{seen}/{total}", sep="\t")


if __name__ == "__main__":
    main()
