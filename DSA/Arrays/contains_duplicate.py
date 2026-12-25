
"""
Problem: Contains Duplicate
LeetCode: 217

Description:
Given an integer array nums, return True if any value
appears at least twice. Otherwise, return False.

Approach:
Use a Hash Set to track previously visited numbers.

Time Complexity: O(n) average
Space Complexity: O(n)
"""


def contains_duplicate(nums):
    seen = set()

    for num in nums:
        if num in seen:
            return True

        seen.add(num)

    return False


# Test cases
test_cases = [
    [1, 2, 3, 1],
    [1, 2, 3, 4],
    [1, 1, 1, 3, 3, 4],
    [],
    [5]
]

for nums in test_cases:
    result = contains_duplicate(nums)

    print("\nArray:", nums)
    print("Contains Duplicate:", result)
