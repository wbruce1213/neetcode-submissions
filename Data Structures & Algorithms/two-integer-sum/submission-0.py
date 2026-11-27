class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ansMap = {}
        for i in range(0,len(nums)):
            if ansMap.get(nums[i]) is not None:
                j = ansMap.get(nums[i])
                return [j,i]
            else:
                ansMap[target-nums[i]] = i