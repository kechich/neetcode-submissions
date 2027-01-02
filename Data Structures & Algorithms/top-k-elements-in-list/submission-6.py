class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs={}
        for num in nums:
            freqs[num]=freqs.get(num,0)+1
        bucks=[[]for i in range(len(nums)+1)]
        for num,freq in freqs.items():
            bucks[freq].append(num)
        res=[]
        for i in range(len(bucks)-1,-1,-1):
            while bucks[i]:
                res.append(bucks[i].pop())
                if len(res)==k:
                    return res

        



        