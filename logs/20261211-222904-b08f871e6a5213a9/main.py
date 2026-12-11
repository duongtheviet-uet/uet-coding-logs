name = input()
birth = input()
year = int(input())
birth_year = int(birth.split("-")[2])
age = year - birth_year
if age < 0:
    print(f"Calculated age is negative({age})!")
else:
    d = {
        "name": name,
        "age": age
    }