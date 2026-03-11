#!/usr/bin/env python3
"""Cosine similarity — vector-space text comparison."""
import sys, re, math
from collections import Counter

def vectorize(text):
    return Counter(re.findall(r'\w+', text.lower()))

def cosine(a, b):
    keys = set(a) | set(b)
    dot = sum(a.get(k, 0) * b.get(k, 0) for k in keys)
    na = math.sqrt(sum(v*v for v in a.values()))
    nb = math.sqrt(sum(v*v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

if __name__ == "__main__":
    if len(sys.argv) < 3:
        texts = [
            "the quick brown fox jumps over the lazy dog",
            "the fast brown fox leaps over the lazy dog",
            "a completely different sentence about cats",
        ]
        for i in range(len(texts)):
            for j in range(i+1, len(texts)):
                s = cosine(vectorize(texts[i]), vectorize(texts[j]))
                print(f"  sim={s:.4f}: {texts[i][:40]!r} vs {texts[j][:40]!r}")
    else:
        print(f"Cosine similarity: {cosine(vectorize(sys.argv[1]), vectorize(sys.argv[2])):.4f}")
