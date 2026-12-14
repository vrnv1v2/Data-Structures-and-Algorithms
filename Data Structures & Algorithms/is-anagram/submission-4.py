from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count1=defaultdict(int)
        count2=defaultdict(int)
        for i in s:
            count1[i]+=1
        for j in t:
            count2[j]+=1
        if count1==count2:
            return True
        else:
            return False
        