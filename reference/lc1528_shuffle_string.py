# AI 작성 참고 풀이 — 나중에 직접 다시 풀기
# Reference solution written with AI. Re-solve it myself later without looking.
# 1528. Shuffle String (Easy)
# https://leetcode.com/problems/shuffle-string/
from typing import List

class Solution:
    def restoreString(self, s: str, indices: List[int]) -> str:
        result = [""] * len(s)
        for ch, i in zip(s, indices):
            result[i] = ch
        return "".join(result)

if __name__ == "__main__":
    print(Solution().restoreString("codeleet", [4, 5, 6, 7, 0, 2, 1, 3]))  # leetcode
