def is_perfect_number(x:int) -> bool:
  uoc = []
  for i in range(1,x):
    if x%i==0:
      uoc.append(i)
  if sum(uoc)==x:
    return True
  else:
    return False

x = int(input())
print(is_perfect_number(x))