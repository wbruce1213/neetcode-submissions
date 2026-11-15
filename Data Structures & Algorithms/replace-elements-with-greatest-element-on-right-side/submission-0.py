class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(0,len(arr)-1):
            curMax = arr[i+1]
            for j in range (i+1,len(arr)):
                if arr[j] > curMax:
                    curMax = arr[j]
            arr[i] = curMax
        arr[len(arr)-1] = -1
        return arr