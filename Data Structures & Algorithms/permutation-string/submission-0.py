# Thoughts:
"""
The first thing is to turn the string s1 into a dictionary
Create a window in string 2
check the first letter in string 2 and determine if the letter is in the dictionary
if so, expand the window by moving right by 1 if not increase left
Make sure that the letters appear consecutively
so for example 'abc' can be as the following:
'abc'
'bac'
'cba'
'acb'
'bca'
'cab'
make sure that the substring only appears once in the window
Meaning: 'ccab' wont work unless you move left pointer one to the right
return True if permutation substirngs exist in the string else return False
"""
class Solution:
    def checkInclusion(self, str1: str, str2: str) -> bool:
        if len(str1) > len(str2):
            return False

        count = Counter(str1)
        window = Counter()
        left = 0

        for right in range(len(str2)):
            # add the new character on the right
            window[str2[right]] += 1

            # window too big: remove the character on the left
            if right - left + 1 > len(str1):
                window[str2[left]] -= 1
                if window[str2[left]] == 0:
                    del window[str2[left]]
                left += 1

            # same letters, same counts: permutation found
            if window == count:
                return True

        return False
        


