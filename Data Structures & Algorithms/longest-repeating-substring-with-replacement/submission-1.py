class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        count = {}
        # The most commom character frequency (the letter we want to keep)
        max_freq = 0
        max_length = 0

        for right in range(len(s)):
            chars = s[right]
            count[chars] = count.get(chars,0) + 1

            max_freq = max(max_freq, count[chars])
            # ckeck if there are too many character 
            if(right - left + 1) - max_freq > k:
                # decrease the frequency of the character that is about to fall out of  the window
                count[s[left]] -= 1

                left += 1

            # return the max length of repeating character

            max_length = max(max_length, right - left + 1)
        return max_length