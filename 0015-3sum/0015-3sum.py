class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        '''#BRUTEFORCE
        nums.sort()
        length=len(nums)
        result1=set()
        for index1 in range(length-2):
            for index2 in range(index1+1,length-1):
                for index3 in range(index2+1,length):
                    number1=nums[index1]
                    number2=nums[index2]
                    number3=nums[index3]
                    total=number1+number2+number3
                    if total==0:
                        result1.add((number1,number2,number3))
        result2=[]
        for tuples in result1:
            lists=list(tuples)
            result2.append(lists)
        return result2'''

        #OPTIMAL
        nums.sort()
        length=len(nums)
        left=0
        result1=set()
        for left in range(length-2):
            middle=left+1
            right=length-1
            while middle<right:
                number1=nums[left]
                number2=nums[middle]
                number3=nums[right]
                total=number1+number2+number3
                if total==0:
                    result1.add((number1,number2,number3))
                    middle+=1
                    right-=1
                elif total>0:
                    right-=1
                else:
                    middle+=1
        result2=[]
        for tuples in result1:
            lists=list(tuples)
            result2.append(lists)
        return result2