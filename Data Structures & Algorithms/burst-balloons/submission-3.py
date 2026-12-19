
class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        cache = {}
        nums = [1] + nums + [1]
        def dfs(i,j):
            if i > j:
                return 0
            ans = 0
            if (i,j) in cache:
                return cache[(i,j)]
            
            for idx in range(i, j+1):
                if (i,idx-1) not in cache:
                    cache[(i,idx-1)] = dfs(i,idx-1)
                if (idx+1,j) not in cache:
                    cache[(idx+1,j)] = dfs(idx+1,j)
                ans = max(ans, nums[i-1]*nums[idx]*nums[j+1] + cache[(i,idx-1)] + cache[(idx+1,j)])
            cache[(i,j)] = ans
            return ans


        return dfs(1,len(nums)-2)