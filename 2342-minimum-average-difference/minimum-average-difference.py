class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        Min = float('inf')
        ans = 0

        sum1 = 0
        total = sum(nums)
        
        for i in range(n):
            sum1 += nums[i]
            sum2 = total-sum1

            if i == n-1:
                Avg2 = 0
            else:
                Avg2 = sum2//(n-i-1)

            Avg1 = sum1//(i+1)
            
            diff = abs(Avg1-Avg2)

            if diff < Min:
                Min = diff
                ans = i
                
        return ans