a = int(input("Enter Mathematics marks:"))
b = int(input("Enter Python marks:"))
c = int(input("Enter Chemistry marks:"))

total = a + b + c
average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)