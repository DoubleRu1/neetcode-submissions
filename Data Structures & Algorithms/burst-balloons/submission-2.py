
class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        cache = {}
        nums = [1] + nums + [1]
        ans = 0
        for i in range(1,len(nums)-1):
            remain = tuple(nums[1:i]+nums[i+1:-1])
            if remain not in cache:
                cache[remain] = self.maxCoins(list(remain))
            ans = max(nums[i-1]*nums[i]*nums[i+1] + cache[remain], ans)
        return ans