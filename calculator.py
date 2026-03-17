def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b


while True:   # 🔥 loop start (program बंद होणार नाही)

    print("\n===== Calculator =====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print("👋 Exiting Calculator... Bye!")
        break   # 🔥 loop बंद

    if choice not in ["1", "2", "3", "4"]:
        print("❌ Invalid Choice, try again!")
        continue   # परत menu दाखव

    try:
        num1 = float(input("Enter First Number: "))
        num2 = float(input("Enter Second Number: "))
    except:
        print("❌ Please enter valid numbers")
        continue

    if choice == "1":
        print("Result:", add(num1, num2))

    elif choice == "2":
        print("Result:", sub(num1, num2))

    elif choice == "3":
        print("Result:", mul(num1, num2))

    elif choice == "4":
        if num2 == 0:
            print("❌ Cannot Divide By Zero")
        else:
            print("Result:", div(num1, num2))