nested_tuple = (
    ("Amruta", 18),
    ("Priya", 19),
    ("Rahul", 20),
    ("Pragati", 17)
)


sorted_students = sorted(nested_tuple, key=lambda x: x[1])

print("Original Nested Tuple:")
print(nested_tuple)

print("\nSorted Students (by age):")
print(sorted_students)
