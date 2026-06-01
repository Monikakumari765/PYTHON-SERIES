# Function that prints but doesn't return
def display_info(name, age):
    print(f"Name: {name}")
    print(f"Age: {age}")

# Call function
display_info("John", 25)

# This function returns None
result = display_info("Alice", 30)
print(type(result))  