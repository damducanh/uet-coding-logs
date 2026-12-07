inp = [int(x) for x in input().split()]

copy = []
for i in range(len(inp)):
  if inp[i] not in copy:
    copy.append(inp[i])

print(copy)