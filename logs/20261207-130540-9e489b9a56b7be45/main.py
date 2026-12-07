inp = {}
for i in input().split():
  a, b = i.split(':', 1)
  if a not in inp:
    inp[a] = []
  inp[a].append(b)

print(inp)