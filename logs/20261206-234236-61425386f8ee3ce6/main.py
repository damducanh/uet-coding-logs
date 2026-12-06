def check_word(word, available, required):
  word = word.lower()
  required = required.lower()
  if len(word)<4:
    return False
  if required not in word:
    return False
  if not uses_only(word, available):
    return False
  return True

def uses_only(word, available):
  word = word.lower()
  available = available.lower()
  for k in word:
    if k not in available:
      return False
  return True

def uses_all(word, required):
  word = word.lower()
  required = required.lower()
  for k in required:
    if k not in word:
      return False
  return True

def word_score(word, available):
  diem = 1 if len(word) == 4 else len(word)
  if uses_all(word,available):
    diem += 7
  return diem

available = input().strip()
required = input().strip()
n = int(input())
total = 0

for _ in range(n):
  word = input().strip()
  if check_word(word, available, required):
    diem = word_score(word, available)
  else:
    diem = 0
  print(f"{word} {diem}")
  total += diem
print(f"Total: {total}")