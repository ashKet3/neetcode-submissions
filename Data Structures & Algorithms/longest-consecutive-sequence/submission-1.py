class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        nums = set(nums)

        for num in nums:
            if num - 1 in nums:
                continue 

            j = num
            count = 1
            while j + 1 in nums:
                j = j + 1
                count = count + 1

            longest = max(longest, count)
        return longest
            
