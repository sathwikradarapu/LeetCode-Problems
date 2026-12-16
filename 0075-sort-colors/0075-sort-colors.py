class Solution:
    def sortColors(self, nums: list[int]) -> None:
        #BRUTEFORCE
        length=len(nums)
        for index1 in range(length-1):
            for index2 in range(index1+1,length):
                if nums[index1]>nums[index2]:
                    temporary=nums[index1]
                    nums[index1]=nums[index2]
                    nums[index2]=temporary