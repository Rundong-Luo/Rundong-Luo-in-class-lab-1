"""Part 3: Tuples as Records
A tuple is immutable. In databases, 'tuple' can also mean a row/record.
"""

students = [
    (1, "Alice", "GSAS", 32),
    (2, "Bob", "Tandon", 28),
    (3, "Carol", "GSAS", 40)
]
# columns: (id, name, school, credits)

# TODO 1: Print the name for each record
for row in students:
    print(row[1])

# TODO 2: Try to change Bob’s credits directly (observe the error)
# students[1][3] = 30

# TODO 3: Create a new tuple for Bob with credits=30 and replace the old record in the list
new_bob = (2, "Bob", "Tandon", 30)
students[1] = new_bob
print(students)

# Reflection (answer in a comment):
# TODO: Why might immutability be good for data integrity?
# Because data cannot be changed is safer in terms of data integrity.
