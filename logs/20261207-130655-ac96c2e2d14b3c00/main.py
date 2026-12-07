inp = [int(x) for x in input().split()]
k = int(input())

p = set()
n = len(inp)

for i in range(n):
  for j in range(i+1, n):
    if inp[i] + inp[j] == k:
      p.add((inp[i], inp[j]))

result = sorted(list(p), key = lambda x: x[0])
print(result)