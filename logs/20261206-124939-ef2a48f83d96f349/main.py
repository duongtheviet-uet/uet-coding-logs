def uses_only(word, available):
    for c in word.lower():
        if c not in available.lower():
            return False
    return True

def uses_all(word, required):
    for c in required.lower():
        if c not in word.lower():
            return False
    return True

def check_word(word, available, required):
    return len(word) >= 4 and uses_only(word, available) and uses_all(word, required)

def word_score(word, available, required):
    if not check_word(word, available, required):
        return 0
    score = len(word) if len(word) > 4 else 1
    if uses_all(word, available):
        score += 7
    return score

available = input().lower()
required = input().lower()
n = int(input())
total = 0

for i in range(n):
    word = input().lower()
    score = word_score(word, available, required)
    print(word, score)
    total += score

print("Total:", total)