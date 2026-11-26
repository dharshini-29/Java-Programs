
name = input("Enter student name: ")

print("Enter marks in 3 subjects:")
m1 = int(input())
m2 = int(input())
m3 = int(input())

total = m1 + m2 + m3
average = total / 3

print("Student Name:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")
