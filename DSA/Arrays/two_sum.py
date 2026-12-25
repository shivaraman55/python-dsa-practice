
"""
Problem: Two Sum

Description:
Given an array of integers nums and an integer target,
return the indices of two numbers whose sum equals target.

Approach:
Use a Hash Map (Dictionary) to store previously visited numbers.

Time Complexity: O(n)
Space Complexity: O(n)
"""


def two_sum(nums, target):
    seen = {}

    for index, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], index]

        seen[num] = index

    return []



# Test cases
test_cases = [
    ([2, 7, 11, 15], 9),
    ([3, 2, 4], 6),
    ([3, 3], 6),
    ([1, 5, 8, 10], 18),
    ([1, 2, 3], 10)
]

for numbers, target in test_cases:
    result = two_sum(numbers, target)

    print("\nArray:", numbers)
    print("Target:", target)
    print("Indices:", result)

    if result:
        print("Numbers:", numbers[result[0]], "+", numbers[result[1]])