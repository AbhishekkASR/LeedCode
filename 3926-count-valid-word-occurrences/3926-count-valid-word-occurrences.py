from collections import Counter

class Solution:
    def countWordOccurrences(self, chunks: List[str], queries: List[str]) -> List[int]:
        s = ''.join(chunks)
        words = []
        word = []

        for i, ch in enumerate(s):
            if ch.islower() or (ch == '-' and i > 0 and i < len(s)-1 and s[i-1].islower() and s[i+1].islower()):
                word.append(ch)
            else:
                if word:
                    words.append(''.join(word))
                    word = []

        if word:
            words.append(''.join(word))

        freq = Counter(words)
        return [freq[q] for q in queries]