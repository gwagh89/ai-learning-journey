# dictionary.py

# Creating a dictionary
student = {
    "name": "Gaurav",
    "age": 27,
    "course": "Python"
}

# Access values
print("Student Name:", student["name"])

# Add a new key-value pair
student["city"] = "Pune"
print("Updated dictionary:", student)

# Loop through dictionary
for key, value in student.items():
    print(f"{key} -> {value}")