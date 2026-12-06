def factorial(n: int) -> int:
    if n==0 or n==1:
      return 1
    else:
      k = 1
      for i in range(1,n+1):
        k *= i
      return k

n = int(input())
print(factorial(n)) 