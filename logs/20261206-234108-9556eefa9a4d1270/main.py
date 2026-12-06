def index_of_k(arr, k) -> int:
    for i in range(len(arr)):
      if arr[i]==k:
        return arr.index(arr[i]) + 1
    return -1


arr = list(map(int, input().split()))
k = int(input())
print (index_of_k(arr, k))