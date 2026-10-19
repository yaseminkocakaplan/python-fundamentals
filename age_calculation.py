name = input("What's your name? ")
birth_year_str = input("What is your year of birth? ")
birth_year = int(birth_year_str)
current_year = 2026
age = current_year - birth_year
print(f"Hello {name}, as of the year {current_year}, you are {age} years old.")