class Solution:
    def rate(self,arr,hours):
        n=len(arr)
        time=0
        for i in range(n):
            time+=math.ceil(arr[i]/hours)
        return time
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
        n=len(piles)
        low=1
        high=max(piles)
        while(low<=high):
            mid=(high+low)//2
            totime=self.rate(piles,mid)
            if totime<=h:
                high=mid-1
            else:
                low=mid+1
        return low