class Solution:
    def containsDuplicate(self, nums):
        seen = set()

        for i in nums:
            if i in seen:
                return True
            seen.add(i)

        return False


# Create object
obj = Solution()

# Test cases
nums = [1, 2, 3, 1]
print(obj.containsDuplicate(nums))  # True

nums = [1, 2, 3, 4]
print(obj.containsDuplicate(nums))  # False

nums = [1, 1, 1, 3, 3, 4]
print(obj.containsDuplicate(nums))  # True