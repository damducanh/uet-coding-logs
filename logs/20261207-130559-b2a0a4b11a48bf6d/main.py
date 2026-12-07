inp = [int(x) for x in input().split()]
d = {"positives":0, "negatives":0, "zeros":0}

for i in range(len(inp)):
  if inp[i]>0:
    d["positives"] += 1
  elif inp[i]<0:
    d["negatives"] += 1
  else:
    d["zeros"] += 1

print(d)