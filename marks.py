subjects = ["EEE", "CHY", "PHY", "C++", "Calculus", "English"]
marks = []

for s in subjects:
    m = int(input(s + " marks: "))
    marks.append(m)

print(marks)
total = sum(marks)
avg = total / len(marks)
print("Total:", total)
print("Average:", round(avg, 2))
print("Highest:", max(marks))
print("Lowest:", min(marks))