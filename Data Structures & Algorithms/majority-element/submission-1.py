class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = {}
        for i in nums:
            count[i] = count.get(i,0)+1
        result = sorted(count,key = count.get,reverse = True)

        return result[0] 