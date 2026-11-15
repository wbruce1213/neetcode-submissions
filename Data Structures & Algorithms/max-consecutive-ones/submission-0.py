class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maximum = 0
        cur = 0
        for i in nums:
            if i == 1:
                cur = cur + 1
                if cur > maximum: maximum = cur
            else:
                cur = 0
        return maximum