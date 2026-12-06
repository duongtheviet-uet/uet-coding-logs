def factorial(n: int) -> int:
  for i in range(1,n+1):
    factorial(n) = n * i
n = int(input())
print(factorial(n))