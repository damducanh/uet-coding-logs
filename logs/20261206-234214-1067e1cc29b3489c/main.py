def is_isomorphic(a: str, b: str) -> bool:
  ca = [x for x in a]
  cb = [x for x in b]

  k = 0
  for i in range(len(ca)):
    vta = [j for j, x in enumerate(ca) if x == ca[i]]
    vtb = [j for j, x in enumerate(cb) if x == cb[i]]

    if vta != vtb:
      k+=1

  if k == 0:
    return True
  else:
    return False

a, b = input().split()
print(is_isomorphic(a, b))