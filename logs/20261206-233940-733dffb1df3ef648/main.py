def is_prime_number(x:int) -> bool:
  if x>1:
    k = 0
    for i in range(2,int(x/2)):
      if x%i == 0:
        k += 1
        break
    if k>0:
      return False
    else:
      return True
  else:
    return False

x = int(input())
print(is_prime_number(x)) 