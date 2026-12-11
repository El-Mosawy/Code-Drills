class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word1 = {}
        word2 = {}

        for n in s:
            if n in word1:
                word1[n]+=1
            else:
                word1[n]=1
        
        for n in t:
            if n in word2:
                word2[n]+=1
            else:
                word2[n]=1
        
        return word1==word2