class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) == 0:
            return False

        numsMap = {}
        for numInd, numVal in enumerate(nums):
            diff = target - numVal
            if diff in numsMap:
                return [numsMap[diff], numInd]
            numsMap[numVal] = numInd
        return False