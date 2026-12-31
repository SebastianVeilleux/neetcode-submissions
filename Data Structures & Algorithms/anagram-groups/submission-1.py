class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        my_dict = {}
        for word in strs:
            sorted_word = "".join(sorted(word))
            my_dict.setdefault(sorted_word, []).append(word)
        
        return list(my_dict.values())