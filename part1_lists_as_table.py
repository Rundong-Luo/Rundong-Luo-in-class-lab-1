"""Part 1: Lists as Tables
Each row is a list: [id, name, school, credits]
Schema is implicit — your code depends on correct indexes.
"""

students = [
    [1, "Alice", "GSAS", 32],
    [2, "Bob", "Tandon", 28],
    [3, "Carol", "GSAS", 40],
    [4, "Dan", "CAS", 18]
]
# columns: [id, name, school, credits]

# TODO 1: Print all student names (one per line)
for row in students:
    print(row[1])

# TODO 2: Print only the students in GSAS (id and name)
GSAS = []
for row in students:
    if row[2] == 'GSAS':
        GSAS.append(row[:2])
print(GSAS)


# TODO 3: Print students with credits > 30 (name and credits)
credit30 = []
for row in students:
    if row[3] > 30:
        credit30.append([row[1],row[3]])
print(credit30)

# TODO 4: Insert a new student row for: id=5, name='Eve', school='CAS', credits=22
students.append([5,'Eve','CAS', 22])
print(students)

# TODO 5: Update Bob’s credits to 30
students[1][3] = 30

# Reflection (answer in a comment):
# TODO: What breaks if we insert a new column at position 2?
# the line contains 'Caral' will be replaced by the new column