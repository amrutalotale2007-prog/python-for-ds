from datetime import datetime

now = datetime.now()

print("a.", now.strftime("%Y-%m-%d"))
print("b.", now.strftime("%d-%m-%Y"))
print("c.", now.strftime("%B %d, %Y"))
print("d.", now.strftime("%A, %B %d, %Y"))
