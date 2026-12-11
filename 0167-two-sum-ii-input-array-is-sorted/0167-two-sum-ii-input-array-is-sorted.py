class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        '''#BRUTEFORCE
        result=[]
        length=len(numbers)
        for i in range(length-1):
            for j in range(i+1,length):
                number1=numbers[i]
                number2=numbers[j]
                if number1+number2==target:
                    result.extend([i+1,j+1])
                    return result
        return result'''

        '''#OPTIMAL1
        hash_map={}
        length=len(numbers)
        for i in range(length):
            number=numbers[i]
            search=target-number
            if search in hash_map:
                return [hash_map[search]+1,i+1]
            else:
                hash_map[number]=i'''
        
        #OPTIMAL2
        length=len(numbers)
        left=0
        right=length-1
        while left<right:
            if numbers[left]+numbers[right]==target:
                return [left+1,right+1]
            elif numbers[left]+numbers[right]>target:
                right-=1
            else:
                left+=1
        return -1
        