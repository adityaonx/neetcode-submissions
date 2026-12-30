from collections import defaultdict 
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        count_char=defaultdict(int)
        for c in s:
            count_char[c]=count_char[c]+1
        for c in t:
            count_char[c]=count_char[c]-1
        for k,v in count_char.items():
            if v!=0:
                return False
        return True
