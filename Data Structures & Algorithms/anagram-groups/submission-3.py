class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}
        
        for string in strs:
            charCount = [0] * 26
            for char in string:
                charCount[ord(char) - ord('a')] += 1
            key = tuple(charCount)
            if hashMap.get(key) == None:
                hashMap[key] = list()
                hashMap.get(key).append(string)
            else:
                hashMap.get(key).append(string)
        
        return list(hashMap.values())

