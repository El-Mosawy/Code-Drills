class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        count = {}

        for n in nums:
            if n in count:
                return True # if it's already in count, it means we have found a duplicate
            count[n]=1 # if not in hasmap, add the number as a key, with 1 corresponding to first occurrence
        return False

