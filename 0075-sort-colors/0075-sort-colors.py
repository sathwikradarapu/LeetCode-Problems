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
        
        '''#OPTIMAL1
        count0=0
        count1=0
        count2=0
        length=len(nums)
        for element in nums:
            if element==0:
                count0+=1
            elif element==1:
                count1+=1
            else:
                count2+=1
        index=0
        while count0>0:
            nums[index]=0
            count0-=1
            index+=1
        while count1>0:
            nums[index]=1
            count1-=1
            index+=1
        while count2>0:
            nums[index]=2
            count2-=1
            index+=1'''
    
        #OPTIMAL2
        length=len(nums)
        left=0
        middle=0
        right=length-1
        while middle<=right:
            if nums[middle]==0:
                nums[middle]=nums[left]
                nums[left]=0
                left+=1
                middle+=1
            elif nums[middle]==1:
                middle+=1
            else:
                nums[middle]=nums[right]
                nums[right]=2
                right-=1
    
        
