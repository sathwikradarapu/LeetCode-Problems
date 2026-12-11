class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        '''#BRUTEFORCE
        length=len(numbers)
        for i in range(length-1):
            for j in range(i+1,length):
                number1=numbers[i]
                number2=numbers[j]
                total=number1+number2
                if total==target:
                    return [i+1,j+1]
        return -1'''

        #OPTIMAL
        length=len(numbers)
        left=0
        right=length-1
        while left<right:
            number1=numbers[left]
            number2=numbers[right]
            total=number1+number2
            if total==target:
                return [left+1,right+1]
            elif total>target:
                right-=1
            else:
                left+=1
        return -1


        