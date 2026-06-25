numbers = [12, 45, 67, 23, 89, 34]
largest = max(numbers)
print("a. Largest Number:", largest)


duplicate_list = [1, 2, 3, 2, 4, 5, 3, 6]
unique_list = list(set(duplicate_list))
print("\nb. Original List:", duplicate_list)
print("List after removing duplicates:", unique_list)


num_list = [10, 15, 20, 25, 30, 35, 40]
even_count = 0

for num in num_list:
    if num % 2 == 0:
        even_count += 1

print("\nc. Number of even elements:", even_count)

user_numbers = []

print("\nd. Enter 5 numbers:")
for i in range(5):
    num = int(input(f"Enter number {i+1}: "))
    user_numbers.append(num)

print("List entered by user:", user_numbers)

def calculate_average(lst):
    return sum(lst) / len(lst)

average = calculate_average(user_numbers)
print("\ne. Average of numbers:", average)

text = "Python"
char_list = list(text)

print("\nf. String:", text)
print("List of Characters:", char_list)

words = ["Python", "for", "Data", "Science"]
joined_string = " ".join(words)

print("\ng. List:", words)
print("Joined String:", joined_string)
