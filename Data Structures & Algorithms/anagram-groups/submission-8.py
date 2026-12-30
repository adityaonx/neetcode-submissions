from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        main_dict=defaultdict(list)
        for word in strs:
            temp_dict=defaultdict(int)
            for char in word:
                temp_dict[char]+=1
            main_dict[tuple(sorted(temp_dict.items()))].append(word)
        #{{"a":1,"c":1,"t":1}:["act","cat"],{"p":1,"o":1,"t":1,"s":1}:["pots","tops","stop"],{"h":1,"a","t"}:["hat"]}
        ls=[]
        for k,v in main_dict.items():
            ls.append(v)
        return ls