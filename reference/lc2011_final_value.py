# AI 작성 참고 풀이 — 나중에 직접 다시 풀기
# Reference solution written with AI. Re-solve it myself later without looking.
# 2011. Final Value of Variable After Performing Operations (Easy)
# https://leetcode.com/problems/final-value-of-variable-after-performing-operations/
from typing import List

class Solution:
    def finalValueAfterOperations(self, operations: List[str]) -> int:
        x = 0
        for op in operations:
            if "+" in op:
                x += 1
            else:
                x -= 1
        return x

if __name__ == "__main__":
    print(Solution().finalValueAfterOperations(["--X", "X++", "X++"]))  # 1
