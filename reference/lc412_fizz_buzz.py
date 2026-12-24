# AI 작성 참고 풀이 — 나중에 직접 다시 풀기
# Reference solution written with AI. Re-solve it myself later without looking.
# 412. Fizz Buzz (Easy)
# https://leetcode.com/problems/fizz-buzz/
from typing import List

class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        result = []
        for i in range(1, n + 1):
            if i % 15 == 0:
                result.append("FizzBuzz")
            elif i % 3 == 0:
                result.append("Fizz")
            elif i % 5 == 0:
                result.append("Buzz")
            else:
                result.append(str(i))
        return result

if __name__ == "__main__":
    print(Solution().fizzBuzz(15))
