class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        bucketSort = [[] for i in range(len(nums) + 1)] # init bucket sort

        # count nums

        count = defaultdict(int)

        result = []

        for num in nums:
            count[num] += 1

        # add to bucket sort
        for num in count:
            bucketSort[count[num]].append(num)

        # return top k
        for i in range(len(bucketSort) - 1,0, -1):
            for num in bucketSort[i]:
                result.append(num)
            if len(result) == k:
                return result
                

            
            

        