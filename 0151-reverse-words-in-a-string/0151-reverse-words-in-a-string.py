class Solution:
    def reverseWords(self, s: str) -> str:
        words=s.split()
        n=len(words)
        l=0
        r=n-1
        while(l<r):
            words[l],words[r]=words[r],words[l]
            l+=1
            r-=1
        return " ".join(words)