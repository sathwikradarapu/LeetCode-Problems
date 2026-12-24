class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        '''#BRUTEFORCE
        length=len(nums)
        maximum_sum=0
        for index in range(length-k+1):
            sub_array=nums[index:index+k]
            sub_array_set=set(sub_array)
            sub_array_set_length=len(sub_array_set)
            if sub_array_set_length==k:
                sub_array_sum=sum(sub_array)
                maximum_sum=max(maximum_sum,sub_array_sum)
        return maximum_sum'''

        # OPTIMAL
        length = len(nums)
        window_sum = 0
        count = {}

        for index in range(k):
            number = nums[index]
            window_sum = window_sum + number
            count[number] = count.get(number, 0) + 1

        maximum_sum = 0

        if len(count) == k:
            maximum_sum = window_sum

        for index in range(k, length):
            remove = nums[index-k]
            window_sum = window_sum - remove

            count[remove] = count[remove] - 1
            if count[remove] == 0:
                del count[remove]

            number = nums[index]
            window_sum = window_sum + number
            count[number] = count.get(number, 0) + 1

            if len(count) == k:
                maximum_sum = max(maximum_sum, window_sum)

        return maximum_sum

        