class Solution:
    def sortColors(self, nums: list[int]) -> None:
        '''#BRUTEFORCE
        length=len(nums)
        for index1 in range(length-1):
            for index2 in range(index1+1,length):
                if nums[index1]>nums[index2]:
                    temporary=nums[index1]
                    nums[index1]=nums[index2]
                    nums[index2]=temporary'''
        
        #OPTIMAL
        length=len(nums)
        left=0
        middle=0
        right=length-1
        while middle<=right:
            if nums[middle]==1:
                middle+=1
            elif nums[middle]==2:
                nums[middle]=nums[right]
                nums[right]=2
                right-=1
            else:
                nums[middle]=nums[left]
                nums[left]=0
                left+=1
                middle+=1
        
