class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        results = []
        for i, val in enumerate(nums):
            if i > 0 and val == nums[i - 1]:
                continue
            
            left, right = i + 1, len(nums) - 1

            while left < right:
                total = val + nums[left] + nums[right]

                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    results.append([val, nums[left], nums[right]])

                    left += 1
                    right -= 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
        return results
