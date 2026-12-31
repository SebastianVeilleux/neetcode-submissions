class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        my_dict = {}
        for word in strs:
            sorted_word = "".join(sorted(word))
            my_dict.setdefault(sorted_word, []).append(word)
        
        for values in my_dict.values():
            result.append(values)

        return result