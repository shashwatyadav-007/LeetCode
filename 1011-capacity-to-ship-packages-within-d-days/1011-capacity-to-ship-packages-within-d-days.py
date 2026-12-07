class Solution:
    def capacity(self,arr,days,capacity):
        current_load=0
        day_cnt=1
        for i in range(len(arr)):
            if current_load+arr[i]>capacity:
                day_cnt+=1
                current_load=0
            current_load+=arr[i]
        return day_cnt<=days
           
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low=max(weights)
        high=sum(weights)
        ans=0
        while(low<=high):
            mid=(low+high)//2

            least_capacity=self.capacity(weights,days,mid)
            if least_capacity:
                ans=mid
                high=mid-1
                continue
            else:
                low=mid+1
                continue
        return ans
        