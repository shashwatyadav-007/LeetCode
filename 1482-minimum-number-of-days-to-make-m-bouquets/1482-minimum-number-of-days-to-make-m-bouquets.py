class Solution:
    def possible(self,arr,day,m,k):
        count=0
        bloom_no=0
        for i in range(len(arr)):
            if arr[i]<=day:
                count+=1
            else:
                bloom_no+=count//k
                count=0
        bloom_no+=count//k
        if bloom_no>=m:
            return True
        else:
            return False

    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        n=len(bloomDay)
        ans=-1
        if n<m*k:
            return ans
        low=min(bloomDay)
        high=max(bloomDay)
        while(low<=high):
            mid=(low+high)//2
            if (self.possible(bloomDay,mid,m,k)==True):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans