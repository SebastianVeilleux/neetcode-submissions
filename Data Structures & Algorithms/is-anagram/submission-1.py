class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter = {}

        for i in range(len(s)):
            counter[s[i]] = 1 + counter.get(s[i], 0)

        for i in range(len(t)):
            counter[t[i]] = counter.get(t[i], 0) - 1

        for v in counter.values():
            print (v)
            if (v != 0):
                return False
        
        return True

