user_age = int(input("Please enter your age: "))

if user_age < 18:
    print("Ticket price is $5. (Student Discount)")
elif user_age >= 18 and user_age <= 65:
    print("Ticket price is $10. (Standard Price)")
else:
    print("Ticket price is $8. (Senior Discount)")