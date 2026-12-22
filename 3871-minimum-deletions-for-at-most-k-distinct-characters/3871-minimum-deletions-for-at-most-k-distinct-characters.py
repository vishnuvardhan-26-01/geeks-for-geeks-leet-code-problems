class Solution:
    def minDeletion(self, s, k):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        frequencies = sorted(freq.values(), reverse=True)

        return sum(frequencies[k:])