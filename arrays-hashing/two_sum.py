class Solution:
    def twoSum(self, nums, target):
        freq = {}

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in freq:
                return [freq[complement], i]

            freq[nums[i]] = i

        return []


obj = Solution()

print(obj.twoSum([2, 7, 11, 15], 9))
print(obj.twoSum([3, 2, 4], 6))
print(obj.twoSum([3, 3], 6))