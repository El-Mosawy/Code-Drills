class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = {}

        for s in strs:
            count = [0]*26
            for c in s:
                count[ord(c)-ord("a")]+=1
            key = tuple(count)
            if key in res:
                res[key].append(s)
            else:
                res[key]=[s]
        return list(res.values())



            # key = tuple(count)
            # if key in res:
            #     res[key].append(s)
            # else:
            #     res[key]=[s]
            # This whole piece of code can be replaced by one line: res[tuple(count)].append(s). BUT to use this line we'd need defaultdict(list) which handles creating the empty group on the first lookup if it doesnt exist.