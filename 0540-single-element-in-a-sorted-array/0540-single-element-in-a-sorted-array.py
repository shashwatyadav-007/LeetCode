class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
        elif(nums[0]!=nums[1]):
            return nums[0]
        elif(nums[n-1]!=nums[n-2]):
            return nums[n-1]
        left=1
        right=n-2

        while(left<=right):
            mid=(left+right)//2
            if  nums[mid]!=nums[mid+1] and nums[mid]!=nums[mid-1]:
                return nums[mid]
            if (mid%2==1 and nums[mid-1]==nums[mid])or(mid%2==0 and nums[mid]==nums[mid+1]):
                left=mid+1
            else:
                right=mid-1
        return -1