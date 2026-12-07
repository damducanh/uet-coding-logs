inp = [int(x) for x in input().split()]
copy = [0 for _ in range(len(inp))]

for i in range(len(inp)):
  for j in range(i+1):
    copy[i] += inp[j]

print(copy)