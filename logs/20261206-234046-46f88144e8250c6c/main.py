def sum_of_digits(n: int) -> int:
  so = [int(x) for x in str(n)]
  return sum(so)

n = int(input())
print(sum_of_digits(n))