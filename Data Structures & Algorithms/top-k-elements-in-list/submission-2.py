class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        elementCount = {}
        for i in nums:
            if i not in elementCount:
                elementCount[i] = 1
            else:
                elementCount[i] += 1

        elementValuesList = list(elementCount.values())

        elementValuesList.sort(reverse=True)
        topKelement = elementValuesList[:k]
        result = []
        for key, value in elementCount.items():
            if value in topKelement:
                result.append(key)  
        return result
