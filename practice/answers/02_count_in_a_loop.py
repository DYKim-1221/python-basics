# Answers to practice 02 · Count while you loop


# 1. How many failed?
def count_failed(lines):
    count = 0
    for line in lines:
        if line.endswith("FAILED"):
            count += 1
    return count


# 2. The first failure
def first_failure(lines):
    for line in lines:
        if line.endswith("FAILED"):
            return line
    return None


# 3. Failures in a row
def longest_streak(lines):
    streak = 0
    best = 0
    for line in lines:
        if line.endswith("FAILED"):
            streak += 1
            best = max(best, streak)
        else:
            streak = 0
    return best
