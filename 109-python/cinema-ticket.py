
# The Movie Ticket Booth

# Ask the customer for their name and age
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Function to calculate ticket price and display receipt
def print_receipt(name, age):

    # Determine the ticket price based on age
    if age < 12:
        price = 5.00
    elif age < 65:
        price = 12.00
    else:
        price = 8.00

    # Display the customer's personalized receipt
    print("\n=== Movie Ticket Receipt ===")
    print(f"Customer Name: {name}")
    print(f"Customer Age: {age}")
    print(f"Ticket Price: ${price:.2f}")
    print("============================")
    print(f"Thank you, {name}! Enjoy your movie!")


# Call the function with the customer's name and age
print_receipt(name, age)
