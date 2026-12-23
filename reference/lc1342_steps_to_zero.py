# AI 작성 참고 풀이 — 나중에 직접 다시 풀기
# Reference solution written with AI. Re-solve it myself later without looking.
# 1342. Number of Steps to Reduce a Number to Zero (Easy)
# https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/

class Solution:
    def numberOfSteps(self, num: int) -> int:
        steps = 0
        while num > 0:
            if num % 2 == 0:
                num //= 2
            else:
                num -= 1
            steps += 1
        return steps

if __name__ == "__main__":
    print(Solution().numberOfSteps(14))  # 6
