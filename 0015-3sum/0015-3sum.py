class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        '''#BRUTEFORCE
        nums=sorted(nums)
        length=len(nums)
        result=set()
        for i in range(length-2):
            for j in range(i+1,length-1):
                for k in range(j+1,length):
                    number1=nums[i]
                    number2=nums[j]
                    number3=nums[k]
                    total=number1+number2+number3
                    if total==0:
                        result.add((number1,number2,number3))
        answer=[]
        for i in result:
            answer.append(list(i))
        return answer'''

        #OPTIMAL
        nums=sorted(nums)
        length=len(nums)
        result=set()
        for left in range(length-2):
            middle=left+1
            right=length-1
            while middle<right:
                number1=nums[left]
                number2=nums[middle]
                number3=nums[right]
                total=number1+number2+number3
                if total==0:
                    result.add((number1,number2,number3))
                    middle+=1
                    right-=1
                elif total>0:
                    right-=1
                else:
                    middle+=1
        answer=[]
        for i in result:
            answer.append(list(i))
        return(answer)