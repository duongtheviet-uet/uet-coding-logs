def is_prime_number(x:int) -> bool:
    if x > 1 and x % x == 0 and x % 1 == 0:
      print("True")
    else:
      print("False")
x = int(input())
print(is_prime_number(x))