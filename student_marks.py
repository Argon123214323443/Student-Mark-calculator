students = []
n = int(input("Enter number of students: "))

file = open("marks.csv", "w")

for i in range(n):
    print("\nStudent", i+1)

    name = input("Enter name: ")
    math = int(input("Math marks: "))
    science = int(input("Science marks: "))
    english = int(input("English marks: "))

    file.write(f"{name},{math},{science},{english}\n")

file.close()

file = open("marks.csv", "r")

for line in file:
    data = line.strip().split(",")

    name = data[0]
    math = int(data[1])
    science = int(data[2])
    english = int(data[3])

    total = math + science + english
    average = total / 3

    students.append([name, math, science, english, total, average])

file.close()

students.sort(key=lambda x: x[4], reverse=True)

print("\n-------------------------------------------------------------")
print("Name\tMath\tScience\tEnglish\tTotal\tAverage\tRank")
print("-------------------------------------------------------------")

rank = 1
for s in students:
    print(f"{s[0]}\t{s[1]}\t{s[2]}\t{s[3]}\t{s[4]}\t{s[5]:.2f}\t{rank}")
    rank += 1

print("\nTopper:", students[0][0], "with", students[0][4], "marks.")