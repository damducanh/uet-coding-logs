inp = [x for x in input().split()]

dic = {}
for i in range(0,len(inp),2):
  dic[inp[i+1]] = inp[i]

print(dic)