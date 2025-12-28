def calculate_discount(price, discount_percent):
    # Check if the discount is 20% or higher
    if discount_percent >= 20:
        # Calculate the discount amount
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        # Return the original price if discount is less than 20%
        return price

# --- User Interaction ---

# Prompt the user for input and convert to floats for calculation
try:
    user_price = float(input("Enter the original price: "))
    user_discount = float(input("Enter the discount percentage: "))

    # Call the function and store the result
    result = calculate_discount(user_price, user_discount)

    # Print the output
    if result < user_price:
        print(f"Discount applied! The final price is: {result:.2f}")
    else:
        print(f"No discount applied. The price is: {result:.2f}")
except ValueError:
    print("Invalid input. Please enter numerical values for price and discount.")
