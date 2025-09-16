# Sal's Shipping Calculator

# Ask the user for the weight of their package
weight = float(input("Enter the weight of your package (in pounds): "))

# --------------------
# Ground Shipping
# --------------------
if weight <= 2:
    ground_cost = weight * 1.50 + 20.00
elif weight <= 6:
    ground_cost = weight * 3.00 + 20.00
elif weight <= 10:
    ground_cost = weight * 4.00 + 20.00
else:
    ground_cost = weight * 4.75 + 20.00

# Ground Shipping Premium (flat rate)
premium_cost = 125.00

# --------------------
# Drone Shipping
# --------------------
if weight <= 2:
    drone_cost = weight * 4.50
elif weight <= 6:
    drone_cost = weight * 9.00
elif weight <= 10:
    drone_cost = weight * 12.00
else:
    drone_cost = weight * 14.25

# --------------------
# Determine the cheapest option
# --------------------
cheapest_cost = min(ground_cost, premium_cost, drone_cost)

if cheapest_cost == ground_cost:
    method = "Ground Shipping"
elif cheapest_cost == premium_cost:
    method = "Ground Shipping Premium"
else:
    method = "Drone Shipping"

# Print results
print(f"\nShipping costs for a package weighing {weight} lb:")
print(f"Ground Shipping: ${ground_cost:.2f}")
print(f"Ground Shipping Premium: ${premium_cost:.2f}")
print(f"Drone Shipping: ${drone_cost:.2f}")
print(f"\nCheapest option: {method} at ${cheapest_cost:.2f}")
