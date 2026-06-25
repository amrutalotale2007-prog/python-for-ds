my_tuple = ("Python", 301, "Scala", 95.5, True)
print("a. Tuple:", my_tuple)


print("\nb. First Element:", my_tuple[0])
print("Last Element:", my_tuple[-1])


numbers = (10, 20, 30, 40, 50)
print("\nc. Middle 3 Elements:", numbers[1:4])


tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
concat_tuple = tuple1 + tuple2
print("\nd. Concatenated Tuple:", concat_tuple)


print("\ne. Reversed Tuple:", numbers[::-1])


sample_tuple = (1, 2, 3, 2, 4, 2, 5)
print("\nf. Count of 2:", sample_tuple.count(2))


print("\ng. Index of 4:", sample_tuple.index(4))

element = 3
if element in sample_tuple:
    print("\nh. Element", element, "exists in the tuple.")
else:
    print("\nh. Element", element, "does not exist in the tuple.")

my_list = ["Python", "OS", "Scala", "CN"]
converted_tuple = tuple(my_list)
print("\ni. List:", my_list)
print("Converted Tuple:", converted_tuple)

unsorted_tuple = (50, 10, 40, 20, 30)
sorted_tuple = tuple(sorted(unsorted_tuple))
print("\nj. Sorted Tuple:", sorted_tuple)

repeat_tuple = ("Python", "Scala")
print("\nk. Repeated Tuple:", repeat_tuple * 3)

immutable_tuple = (10, 20, 30)

print("\nl. Checking Tuple Immutability:")
try:
    immutable_tuple[1] = 99
except TypeError as e:
    print("Tuple is immutable! Error:", e)
