class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited = {}
        visited[nums[0]] = 0
        for i in range(1,len(nums)):
            if ( (target - nums[i]) in visited):
                return [visited[target - nums[i]], i]
            visited[nums[i]] = i
