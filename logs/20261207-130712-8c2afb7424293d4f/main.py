inp = [int(x) for x in input().split()]

copy = []
for i in range(len(inp)):
  copy.append(inp.count(inp[i]))

big = max(copy)
so = []
for i in range(len(inp)):
  if inp.count(inp[i]) == big:
    so.append(inp[i])

k = min(so)
print(k)