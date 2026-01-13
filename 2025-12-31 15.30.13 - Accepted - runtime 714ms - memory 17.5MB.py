class Solution:
    def waysToReachTarget(self, target: int, types: List[List[int]]) -> int:
        MOD = 10**9 + 7
        n = len(types)
        
        # dp[j] = number of ways to get exactly j points
        dp = [0] * (target + 1)
        dp[0] = 1
        
        for count, marks in types:
            # Process each question type
            # Need to iterate backwards to avoid using same type multiple times in one iteration
            new_dp = dp[:]
            for num_solved in range(1, count + 1):
                points = num_solved * marks
                if points > target:
                    break
                for j in range(points, target + 1):
                    new_dp[j] = (new_dp[j] + dp[j - points]) % MOD
            dp = new_dp
        
        return dp[target]