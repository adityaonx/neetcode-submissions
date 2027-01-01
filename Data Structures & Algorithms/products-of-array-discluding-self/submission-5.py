class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref=[1]*len(nums)
        for i in range(1,len(nums)):
            pref[i]=pref[i-1]*nums[i-1]
        suff=[1]*len(nums)
        for i in range(len(nums)-2,-1,-1):
            suff[i]=suff[i+1]*nums[i+1]
        prod=[1]*len(nums)
        for i in range(len(nums)):
            prod[i]=pref[i]*suff[i]
        return prod

