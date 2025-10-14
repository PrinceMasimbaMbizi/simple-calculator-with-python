import math

# The display of the first page
print("===== Simple Calculator =====")
print("1. For simple calculator Press 1")
print("2. For Converting weight Press 2")
print("3. For Converting Distance Press 3")
choice = input("Please enter your choice: ")

# ===== CHOICE 1: Simple Calculator =====
if choice == "1":
    print("For Addition Press +")
    print("For Subtraction Press -")
    print("For Division Press /")
    print("For Multiplication Press *")

    operator = input("Enter your operator here: ")

    if operator == "+":
        numb1 = float(input("Please enter the first number: "))
        numb2 = float(input("Enter the second number: "))
        print(f"The sum is {numb1 + numb2}")

    elif operator == "-":
        numb1 = float(input("Please enter the first number: "))
        numb2 = float(input("Enter the second number: "))
        print(f"The difference is {numb1 - numb2}")

    elif operator == "/":
        numb1 = float(input("Please enter the first number: "))
        numb2 = float(input("Enter the second number: "))
        if numb2 != 0:
            print(f"The result is {numb1 / numb2}")
        else:
            print("Error: Division by zero!")

    elif operator == "*":
        numb1 = float(input("Please enter the first number: "))
        numb2 = float(input("Enter the second number: "))
        print(f"The product is {numb1 * numb2}")

    else:
        print("Invalid operator")

# ===== CHOICE 2: Weight Conversion =====
elif choice == "2":
    print("Grams to Kilograms: Press 1")
    print("Grams to Tonnes: Press 2")
    print("Kilograms to Grams: Press 3")
    print("Kilograms to Tonnes: Press 4")
    print("Tonnes to Grams: Press 5")
    print("Tonnes to Kilograms: Press 6")
    check = input("Please enter your choice: ")

    if check == "1":
        gtokg = float(input("Enter grams: "))
        print(f"{gtokg} g = {gtokg / 1000:.2f} kg")

    elif check == "2":
        gtot = float(input("Enter grams: "))
        print(f"{gtot} g = {gtot / 1_000_000:.6f} tonnes")

    elif check == "3":
        kgtog = float(input("Enter kilograms: "))
        print(f"{kgtog} kg = {kgtog * 1000:.2f} g")

    elif check == "4":
        kgtot = float(input("Enter kilograms: "))
        print(f"{kgtot} kg = {kgtot / 1000:.3f} tonnes")

    elif check == "5":
        ttog = float(input("Enter tonnes: "))
        print(f"{ttog} tonnes = {ttog * 1_000_000:.2f} g")

    elif check == "6":
        ttokg = float(input("Enter tonnes: "))
        print(f"{ttokg} tonnes = {ttokg * 1000:.2f} kg")

    else:
        print("Invalid weight conversion choice.")

# ===== CHOICE 3: Distance Conversion =====
elif choice == "3":
    print("Metres to Kilometres: Press 1")
    print("Kilometres to Metres: Press 2")
    distance = input("Please pick your choice: ")

    if distance == "1":
        metres = float(input("Enter metres: "))
        print(f"{metres} m = {metres / 1000} km")

    elif distance == "2":
        km = float(input("Enter kilometres: "))
        print(f"{km} km = {km * 1000} m")

    else:
        print("Invalid distance conversion choice.")

# ===== INVALID CHOICE =====
else:
    print("Invalid choice. Please select 1, 2, or 3.")
