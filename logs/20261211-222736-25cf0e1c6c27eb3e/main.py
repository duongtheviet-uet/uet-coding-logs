name = input()
birth = input()
current_year = int(input())
year = int(birth.split("-")[2])
age = current_year - year
if age < 0:
    print(f"Calculated age is negative({age})!")
else:
    d = {
        "name": name,
        "age": age
    }