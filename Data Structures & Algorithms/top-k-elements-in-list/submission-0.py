class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        top_elements={}
        output=[]
        for num in nums:
            if num in top_elements:
                top_elements[num]+=1
            else:
                top_elements[num]=1
        sorted_nums = dict(sorted(top_elements.items(), key=lambda item: item[1], reverse=True))
        #print(sorted_nums)

        output = list(sorted_nums.keys())
        return output[:k]
