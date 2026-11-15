class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        end = len(nums)-1
        i = 0
        count = 0
        while i <= end:
            if val == nums[i]:
                nums[i] = nums[end]
                end = end - 1
                count += 1
            else: i+=1
        return len(nums) - count