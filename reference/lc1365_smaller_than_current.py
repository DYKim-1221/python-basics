# AI 작성 참고 풀이 — 나중에 직접 다시 풀기
# Reference solution written with AI. Re-solve it myself later without looking.
# 1365. How Many Numbers Are Smaller Than the Current Number (Easy)
# https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/
from typing import List

class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        first_pos = {}
        for i, n in enumerate(sorted(nums)):
            if n not in first_pos:
                first_pos[n] = i
        return [first_pos[n] for n in nums]

if __name__ == "__main__":
    print(Solution().smallerNumbersThanCurrent([8, 1, 2, 2, 3]))  # [4, 0, 1, 1, 3]
