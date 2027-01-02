# Student Information Management

student = {
    "name": "Bhagya",
    "age": 22,
    "branch": "ECE",
    "college": "BKEC",
    "cgpa": 8.65
}

# Display student information

print("Student Details")

print("Name:", student["name"])
print("Age:", student["age"])
print("Branch:", student["branch"])
print("College:", student["college"])
print("CGPA:", student["cgpa"])

# Update CGPA
student["cgpa"] = 8.8

print("Updated CGPA:", student["cgpa"])