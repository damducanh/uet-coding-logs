inpo = eval(input())
inpt = eval(input())

xep = {}
for k in sorted(set(inpo) | set(inpt)):
  xep[k] = inpo.get(k, 0) + inpt.get(k, 0)

print(xep)