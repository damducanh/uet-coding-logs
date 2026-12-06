def uses_only(word: str, available: str) -> bool:
  for k in word:
    if k not in available:
      return False
  return True

def uses_all(word: str, required: str) -> bool:
  for k in required:
    if k not in word:
      return False
  return True
  

word = input().lower()
letters = input().lower()
  

print(uses_only(word, letters))
print(uses_all(word, letters))


