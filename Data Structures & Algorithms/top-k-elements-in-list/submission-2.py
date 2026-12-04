class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        top_elements={}
        buckets = [[] for i in range(len(nums)+1)]
        #print(buckets)
        output=[]
        for num in nums:
            if num in top_elements:
                top_elements[num]+=1
            else:
                top_elements[num]=1
        # sorted_nums = dict(sorted(top_elements.items(), key=lambda item: item[1], reverse=True))
        #print(sorted_nums)
        for num,frequency in top_elements.items():
            buckets[frequency].append(num)
        
        for i in range(len(buckets)-1,-1,-1):
            for num in buckets[i]:
                output.append(num)
                if len(output)==k:
                    return output

