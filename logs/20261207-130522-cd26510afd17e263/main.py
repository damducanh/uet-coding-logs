inp = [int(x) for x in input().split()]
k = int(input())

for i in range(k):
  copy = inp[0]
  inp.remove(copy)
  inp.append(copy)

print(tuple(inp))