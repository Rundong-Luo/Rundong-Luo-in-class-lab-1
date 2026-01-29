"""Part 4: Indexing with a Dictionary (id -> row)
This mimics a database index for fast lookups.
"""

students = [
    {"id": 1, "name": "Alice", "school": "GSAS", "credits": 32},
    {"id": 2, "name": "Bob", "school": "Tandon", "credits": 30},
    {"id": 3, "name": "Carol", "school": "GSAS", "credits": 40},
    {"id": 4, "name": "Dan", "school": "CAS", "credits": 18}
]

# Build an index: id -> student row
index_by_id = {}
for row in students:
    index_by_id[row["id"]] = row

# TODO 1: Use index_by_id to print the record for id=3
print(index_by_id[3])

def find_by_id(index, student_id):
    """Return the row for student_id, or None if missing."""
    # TODO 2: implement
    if student_id in index.keys():
        return [index[student_id]]
    else:
        return None
result = find_by_id(index_by_id, 2)
print(result)

# TODO 3: Insert a new student into BOTH students and index_by_id
#   Example: {"id": 5, "name": "Eve", "school": "CAS", "credits": 22}
students.append({"id": 5, "name": "Eve", "school": "CAS", "credits": 22})
print(students)
index_by_id[5] = {"id": 5, "name": "Eve", "school": "CAS", "credits": 22}
print(index_by_id)

# TODO 4: Update a student’s credits using the index (show list reflects it too)
def update_credit(index, new_credit):
    if index in index_by_id.keys():
        index_by_id[index]['credits'] = new_credit
    return
update_credit(2,123)
print(index_by_id)

# Reflection (answer in a comment):
# TODO: Why is dict lookup conceptually faster than scanning a list?
# Because it uses look-up strategy rather than scanning, it can locate the answer directly.