students={
    "Renu":90,
    "Rithika":80,
    "Dhashni":100
    }
highest = max(students, key=students.get)

print("highest Mark Student:",highest)
print("Mark:", students[highest])
