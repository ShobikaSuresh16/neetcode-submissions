class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        answer = {}
        for i,n in enumerate(nums):
            answer[n] = i

        for i,n in enumerate(nums):
            diff = target - n
            if diff in answer and answer[diff] != i :
                return[i, answer[diff]]

        return []

        

