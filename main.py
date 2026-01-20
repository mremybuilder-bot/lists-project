natural_numbers = [i for i in range(1, 1001)]
num = input("Enter a number: ")
if num.isdigit():
    num = int(num)
    if num in natural_numbers:
        print(f"{num} is a natural number.")
    else:
        print(f"{num} is NOT a natural number.")
else:
    print("That is not a valid integer.")