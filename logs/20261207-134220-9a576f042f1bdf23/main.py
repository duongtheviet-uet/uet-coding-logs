def sum_of_digits(n: int) -> int:
    total = 0
    while n > 0:
      digit = n % 10
      total = total + digit
      n = n // 10
    return total
n = int(input())
print(sum_of_digits(n))