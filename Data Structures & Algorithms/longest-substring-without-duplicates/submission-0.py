class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        counts = {}
        best = 0

        for right in range(len(s)):
            # 1. add the new letter
            if s[right] in counts:
                counts[s[right]] += 1
            else:
                counts[s[right]] = 1

            # 2. shrink until the new letter is no longer a duplicate
            while counts[s[right]] > 1:
                counts[s[left]] -= 1
                left += 1

            # 3. update the high score
            best = max(best, right - left + 1)

        return best