class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_dict={}
        for num in nums:
            count_dict[num]=count_dict.get(num,0)+1
        heap=[]
        for num,count in count_dict.items():
            heapq.heappush_max(heap,(count,num))
        res=[]
        for i in range(k):
            res.append(heapq.heappop_max(heap)[1])
        return res

              
            

