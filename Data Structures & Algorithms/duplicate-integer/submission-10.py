class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # I think here we can use Set to solve singlton issue
        if len(nums) == 0:
            return False
        numSet = set()
        for num in nums:
            if num in numSet:
                return True
            numSet.add(num)
        return False