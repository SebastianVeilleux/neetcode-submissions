class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counterS = {}
        counterT = {}

        for char in s:
            counterS[char] = 1 + counterS.get(char, 0)
        
        for char in t:
            counterT[char] = 1 + counterT.get(char, 0)

        if (len(counterS) != len(counterT)):
            return False

        for key in counterS:
            if (counterS.get(key) != counterT.get(key, 0)):
                return False
        
        return True
                

