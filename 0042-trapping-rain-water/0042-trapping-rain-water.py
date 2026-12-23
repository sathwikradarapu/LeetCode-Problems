class Solution:
    def trap(self, height: List[int]) -> int:
        '''#BRUTEFORCE
        length=len(height)
        totalWater=0
        for index1 in range(length):
            leftMax=float("-inf")
            rightMax=float("-inf")
            for index2 in range(index1+1):
                leftMax=max(leftMax,height[index2])
            for index3 in range(index1,length):
                rightMax=max(rightMax,height[index3])
            currentHeight=min(leftMax,rightMax)
            currentWater=currentHeight-height[index1]
            totalWater+=currentWater
        return totalWater'''

        #OPTIMAL
        length=len(height)
        left=0
        right=length-1
        leftmax=height[left]
        rightmax=height[right]
        totalwater=0
        while left<right:
            if leftmax<rightmax:
                left+=1
                leftmax=max(leftmax,height[left])
                currentwater=leftmax-height[left]
            else:
                right-=1
                rightmax=max(rightmax,height[right])
                currentwater=rightmax-height[right]
            totalwater+=currentwater
        return totalwater