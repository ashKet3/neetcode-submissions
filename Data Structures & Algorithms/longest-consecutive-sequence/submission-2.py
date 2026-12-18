class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        nums = set(nums)

        for num in nums:
            if num - 1 in nums:
                continue
            
            count = 1
            k = num
            while k + 1 in nums:
                count += 1
                k += 1
            
            longest = max(longest, count)
        return longest 