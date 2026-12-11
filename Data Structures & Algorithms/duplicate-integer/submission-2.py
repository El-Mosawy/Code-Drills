class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        count={}

        for n in nums:
            if n in count:
                count[n]+=1
                if count[n]>1:
                    return True
            else:
                count[n]=1
        return False
        
        # for x in count:
        #     if count[x]>1:
        #         return True
        # return False
