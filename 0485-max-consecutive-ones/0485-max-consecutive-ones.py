class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        #OPTIMAL
        length=len(nums)
        count1=0
        count2=0
        for index in range(length):
            number=nums[index]
            if number==1:
                count1+=1
            else:
                count2=max(count1,count2)
                count1=0
        return max(count2,count1)

        
