class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        #BRUTEFORCE
        length=len(nums)
        count1=0
        count2=0
        for index in range(length):
            number=nums[index]
            if number==1:
                count1+=1
            else:
                count1=0
            count2=max(count1,count2)
        return count2