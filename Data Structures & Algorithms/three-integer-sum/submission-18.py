class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums=sorted(nums)
        rec=[]
        for i in range(len(sorted_nums)-2):
            if i > 0 and sorted_nums[i] == sorted_nums[i - 1]:
                continue
            j=i+1
            k=len(nums)-1
            while j<k:
                curr_sum=sorted_nums[i]+sorted_nums[j]+sorted_nums[k]
                if curr_sum==0:
                    rec.append([sorted_nums[i],sorted_nums[j],sorted_nums[k]])
                    j+=1
                    k-=1
                    while j < k and sorted_nums[j] == sorted_nums[j - 1]:
                        j += 1                                        
                    while j < k and sorted_nums[k] == sorted_nums[k + 1]:
                        k -= 1      
                elif curr_sum>0:
                    k-=1
                elif curr_sum<0:
                    j+=1    
        return rec

                
