inp = input().split()

copy = inp[::-1]

print(inp[0], inp[len(inp)-1], tuple(copy))
