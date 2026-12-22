class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        cache = {}

        def recursive(end1, end2):
            if (end1, end2) in cache:
                return cache[(end1, end2)]

            if end1 == 0 or end2 == 0:
                cache[(end1, end2)] = 0
                return 0
            elif text1[end1 - 1] == text2[end2 - 1]:
                cache[(end1, end2)] = recursive(end1 - 1, end2 - 1) + 1
                return cache[(end1, end2)]
            else:
                cache[(end1, end2)] = max(recursive(end1, end2 - 1), recursive(end1 - 1, end2))
                return cache[(end1, end2)]

        return recursive(len(text1), len(text2))
