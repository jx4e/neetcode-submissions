class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefixes = [1] * n
        postfixes = [1] * n
        out = [0] * n

        for i in range(1, n):
            prefixes[i] = prefixes[i - 1] * nums[i - 1]
        
        for i in range(n - 2, -1, -1):
            postfixes[i] = postfixes[i + 1] * nums[i + 1]

        for i in range(n):
            out[i] = prefixes[i] * postfixes[i]
        
        return out
