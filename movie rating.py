# Get age as an integer
age = int(input())

# Declare a variable named message with "None"
message = "None"

# Get parental guidance as a boolean (True/False)
with_parent = input() == "true"

# Nested if-else
if age > 18:
    message = "You can watch any movie"

elif age < 18 and with_parent == True:
    message = "You can watch PG-13 movies"

else:
    message = "You can only watch G-rated movies"

# Don't change below this line
print(message)