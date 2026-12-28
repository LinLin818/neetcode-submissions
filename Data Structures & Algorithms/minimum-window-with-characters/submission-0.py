class Solution:
    def is_valid(self, window, count):
        for char in count:
            if window[char] < count[char]:
                return False
        return True

    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        count = Counter(t)
        window = Counter()
        left = 0
        best_start = 0
        best_len = float("inf")

        for right in range(len(s)):
            # add the new character on the right
            window[s[right]] += 1

            # while valid: save it, then try to shrink it
            while self.is_valid(window, count):
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left

                window[s[left]] -= 1
                if window[s[left]] == 0:
                    del window[s[left]]
                left += 1

        if best_len == float("inf"):
            return ""
        return s[best_start : best_start + best_len]
