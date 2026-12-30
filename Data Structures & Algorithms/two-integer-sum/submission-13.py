class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        rem_nums=dict()
        for i,num in enumerate(nums):
            rem=target-num
            if rem in rem_nums:
                return [rem_nums[rem],i]
            rem_nums[num]=i
