class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # we can use set check duplicate nums for this nums only array
        numSet = set()
        for num in nums:
            if num in numSet:
                return True
            numSet.add(num)
        return False