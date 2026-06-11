class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        answer = {}
        for i,n in enumerate(nums):
            diff = target - n
            if diff not in answer:
                answer[n] = i
            else:
                return[answer[diff], i]

        return []

        

