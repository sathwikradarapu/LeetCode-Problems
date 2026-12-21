class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        '''#BRUTEFORCE
        for number in nums:
            if number==0:
                nums.remove(number)
                nums.append(number)'''
        
        '''#OPTIMAL1
        left=0
        right=0
        length=len(nums)
        while left<=right and right<length:
            if nums[right]!=0:
                temp=nums[left]
                nums[left]=nums[right]
                nums[right]=temp
                left+=1
            right+=1'''

        left=0
        length=len(nums)
        for right in range(length):
            if nums[right]!=0:
                temp=nums[left]
                nums[left]=nums[right]
                nums[right]=temp
                left+=1
                

        