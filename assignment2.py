# Create a string variable
greeting = "Hello, World! Welcome to Python programming."

# Extract and print the substring "Python"
print(greeting[7:13])

# Convert the entire string to uppercase
print(greeting.upper())

# Replace "Python" with "World"
updated_greeting = greeting.replace("Python", "World")
print(updated_greeting)

# Define two numbers
x = 25
y = 4

# Perform math operations
print("Sum:", x + y)
print("Difference:", x - y)
print("product:", x * y)
print("Quotient:", x / y) # float division
print("Remainder:", x % y) # modulus
print("Exponent:", x ** y) # x to the power of y
print("Floor Division:", x // y) # integer division

# Create a list of fruits
fruits = ["apple", "pineapple", "cherry", "date"]

# Add "elderberry" to the end of the list
fruits.append("elderberry")

# Remove "pineapple" from the list
fruits.remove("pineapple")

# Print the first and last items
print("First item:", fruits[0])
print("Last item:", fruits[-1])

# Sort the list alphabetically and print it
fruits.sort()
print("Sorted list:", fruits)

# Create two sets
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}
# Print the union of both sets
print("union:", set_a.union(set_b))