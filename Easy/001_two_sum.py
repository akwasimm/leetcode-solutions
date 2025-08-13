"""
Problem: Two Sum (LeetCode #1)
Link: https://leetcode.com/problems/two-sum/
Level: Easy
Approach: HashMap lookup
Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def twoSum(self, nums, target):
        hash_map = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in hash_map:
                return [hash_map[diff], i]
            hash_map[num] = i
