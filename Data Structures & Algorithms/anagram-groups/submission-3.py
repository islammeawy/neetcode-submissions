from collections import defaultdict
from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)

        for string in strs : 
            count = [0] * 26 # a - z 

            for c in string :
                count[ord(c) - ord("a")] +=1

            dic[tuple(count)].append(string)
        
        return list(dic.values())

                    
            
