# Answers to practice 01 · Read a log line


# 1. Who was it?
def user_of(line):
    return line.split()[2]


# 2. At what hour?
def hour_of(line):
    clock = line.split()[1]
    return int(clock.split(":")[0])


# 3. Say it in words
def describe(line):
    parts = line.split()
    clock, user, result = parts[1], parts[2], parts[-1]
    if result == "OK":
        return f"{user} signed in at {clock}"
    return f"{user} could not sign in at {clock}"
