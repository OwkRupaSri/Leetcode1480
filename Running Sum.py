class Solution:
    def runningSum(self,nums):
        for i in range(1,len(nums)):
            nums[i] += nums[i-1]
        return nums
s=Solution()
nums=list(map(int,input().split()))
print(s.runningSum(nums))