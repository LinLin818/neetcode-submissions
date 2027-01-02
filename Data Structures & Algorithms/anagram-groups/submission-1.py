class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [strs]

        anagram = {}

        for i in strs:
            sort_words = ''.join(sorted(i))
            if sort_words not in anagram:
                anagram[sort_words] = [i]
            else:
                anagram[sort_words].append(i)

        return list(anagram.values())

        