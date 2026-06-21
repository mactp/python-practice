def age(a): # a = birth year
    current_year = 2026
    age = current_year - a
    return age

y = "y"
while y == "y":
    try:
        a = int(input("Year of birth: "))
        result = age(a)
        print("Your age is:", result)
    except ValueError:
        print("Please enter a valid year.")
    y = input("Do you want to continue? (y/n): ")