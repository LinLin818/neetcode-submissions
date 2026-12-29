class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        count_dict = {}
        # calculat the difference
        for i in range(len(nums)):
            difference = target - nums[i]
        # if the difference is stored within the dictionary return the indices
            if difference in count_dict:
                return [count_dict[difference], i]
        # append nums[i] , [i] into the dictionary if the difference can't be find
            count_dict[nums[i]] = i
        return  []
                
