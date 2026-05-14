# simple log parser, learning Python

import sys
from collections import Counter

if len(sys.argv) < 2:
    print("usage: python parser.py <logfile>")
    sys.exit(1)

filename = sys.argv[1]

with open(filename) as f:
    text = f.read()

words = text.lower().split()
counts = Counter(words)

print(f"total words: {len(words)}")
print("")
print("top 10:")
for word, n in counts.most_common(10):
    print(f"  {word}: {n}")
