class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        check=set(t)
        start =0
        for ch in s:
            while(start<len(t)):
                if ch==t[start]:
                    start+=1
                    break
                else:
                    start+=1
            else:
                return False
        return True
