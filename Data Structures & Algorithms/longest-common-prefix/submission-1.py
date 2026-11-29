class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""
        i = 0
        common = strs[0]
        while i < (len(strs[0])):
            prefix = common[:i+1]
            print(prefix)
            for str in strs:
                if prefix != str[:i+1] and prefix != "":
                    return prefix[:i]
                if str[:i+1] != prefix:
                    return ""
            i += 1      
        return prefix