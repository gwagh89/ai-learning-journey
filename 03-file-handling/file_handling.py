# file_handling.py

# Write data to file
with open("students.txt", "w") as f:
    f.write("Gaurav,27\n")
    f.write("Rahul,25\n")

# Read data from file
with open("students.txt", "r") as f:
    for line in f:
        name, age = line.strip().split(",")
        print(f"Name: {name}, Age: {age}")