class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        maxCount = 0
        start = 0

        for end in range(len(s)):
            while s[end] in seen:
                seen.remove(s[start])
                start += 1
            
            seen.add(s[end])
            maxCount = max(maxCount, end - start + 1)
            

        return maxCount