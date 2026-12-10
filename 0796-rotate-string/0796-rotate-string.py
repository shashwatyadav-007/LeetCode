class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if (len(s)!=len(goal)):
            return False
        ch=s+s
        if goal in ch:
            return True 
        else:
            return False