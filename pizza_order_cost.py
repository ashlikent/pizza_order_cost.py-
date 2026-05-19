# Pizza Order Cost Calculator
# This program calculates the total cost of a pizza order
# based on pizza size, toppings, and delivery distance.

def calculate_pizza_cost(size, num_toppings, delivery_distance):
    # Determine base price based on pizza size
    if size.lower() == "small":
        base_price = 8
    elif size.lower() == "large":
        base_price = 12
    else:
        raise ValueError("Invalid pizza size. Choose 'small' or 'large'.")

    # Calculate toppings cost
    toppings_cost = num_toppings * 1

    # Calculate delivery fee
    if delivery_distance == 0:
        delivery_fee = 0
    elif delivery_distance <= 5:
        delivery_fee = 2
    else:
        delivery_fee = 2 + (delivery_distance - 5)

    # Calculate total cost
    total_cost = base_price + toppings_cost + delivery_fee
    return total_cost

# Get user input
pizza_size = input("Enter pizza size (small/large): ")
num_toppings = int(input("Enter number of toppings: "))
delivery_distance = int(input("Enter delivery distance in miles: "))

# Calculate total cost
total_cost = calculate_pizza_cost(
    pizza_size,
    num_toppings,
    delivery_distance
)

# Display final result using an f-string
print(f"The total cost of your pizza order is: ${total_cost:.2f}")