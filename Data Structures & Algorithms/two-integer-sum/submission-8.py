class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        sumDict = defaultdict(int) # mapping the num -> index


        for i in range(len(nums)):
            compliment = target - nums[i]

            if compliment in sumDict:
                return [sumDict[compliment], i]
            
            # add to dict

            sumDict[nums[i]] += i
        
        return False




