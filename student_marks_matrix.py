attended = int(input("Enter attended classes: "))
total = int(input("Enter total classes: "))

percentage = (attended / total) * 100

print("Current Attendance:", percentage, "%")

while percentage < 75:
    attended += 1
    total += 1
    percentage = (attended / total) * 100

print("Attendance after recovery:", percentage, "%")
print("Additional classes required:", total - int(input("Enter original total classes again: ")))