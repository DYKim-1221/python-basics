# AI 작성 참고 풀이 — 나중에 직접 다시 풀기
# Reference solution written with AI. Re-solve it myself later without looking.
# 1431. Kids With the Greatest Number of Candies (Easy)
# https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/
from typing import List

class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        most = max(candies)
        return [c + extraCandies >= most for c in candies]

if __name__ == "__main__":
    print(Solution().kidsWithCandies([2, 3, 5, 1, 3], 3))  # [True, True, True, False, True]
