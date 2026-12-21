class Solution:
    def maxArea(self, height: List[int]) -> int:
        '''#BRUTEFORCE
        maximum_area=float("-inf")
        length=len(height)
        for index1 in range(length-1):
            for index2 in range(index1+1,length):
                height1=height[index1]
                height2=height[index2]
                current_height=min(height1,height2)
                current_width=index2-index1
                current_area=current_height*current_width
                maximum_area=max(maximum_area,current_area)
        return maximum_area'''

        #OPTIMAL
        length=len(height)
        left=0
        right=length-1
        maximum_area=float("-inf")
        while left<right:
            height1=height[left]
            height2=height[right]
            current_height=min(height1,height2)
            current_width=right-left
            current_area=current_height*current_width
            maximum_area=max(maximum_area,current_area)
            if height1<height2:
                left+=1
            else:
                right-=1
        return maximum_area