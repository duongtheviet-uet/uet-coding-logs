def is_perfect_number(x:int) -> bool:
    total = 0
    for i in range(1,x+1):
      if x % i == 0:
        total = total + i
    return total == x
x = int(input())
print(is_perfect_number(x))