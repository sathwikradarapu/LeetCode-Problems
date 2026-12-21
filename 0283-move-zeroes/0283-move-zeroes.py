class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        for number in nums:
            if number==0:
                nums.remove(number)
                nums.append(number)
        