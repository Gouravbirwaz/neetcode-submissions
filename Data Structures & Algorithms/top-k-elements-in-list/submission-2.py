from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n=len(nums)

        count=Counter(nums)
        sorted_array=list(sorted(count.items(),key=lambda x:x[1] ,reverse=True))
        sorted_array=[x for x,y in sorted_array]
        return sorted_array[:k] if k < len(sorted_array) else sorted_array

        

        