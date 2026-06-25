student1 = ("Amruta", 18)
student2 = ("Priya", 19)
student3 = ("Rahul", 20)

nested_tuple = (student1, student2, student3)

print("Nested Tuple:", nested_tuple)

print("\n--- Indexing ---")
print("First student tuple:", nested_tuple[0])
print("Name of second student:", nested_tuple[1][0])

print("\n--- Negative Indexing ---")
print("Last student tuple:", nested_tuple[-1])
print("Name of last student:", nested_tuple[-1][0])


print("\n--- Slicing ---")
print("First two students:", nested_tuple[:2])
print("Last two students:", nested_tuple[1:])


print("\n--- All Students ---")
for student in nested_tuple:
    print(f"Name: {student[0]}, Age: {student[1]}")


print("\n--- Reversed Tuple ---")
reversed_tuple = nested_tuple[::-1]
print(reversed_tuple)


print("\n--- Concatenation ---")
student4 = ("Sneha", 21)
new_tuple = (student4,)

concatenated_tuple = nested_tuple + new_tuple
print("After Concatenation:", concatenated_tuple)


print("\n--- Tuple Immutability ---")
try:
    nested_tuple[0] = ("Riya", 22)  
except TypeError as e:
    print("Error:", e)

print("Tuples are immutable and cannot be modified after creation.")
