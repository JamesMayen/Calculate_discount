def calculate_discount(price, discount_percent):
    if discount_percent >= 20: # apply discount only if 20% or higher
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price # return original price if discount < 20%
    
# continous loop
while True:
    
# Prompt user input

    original_price = float(input("\nEnter the original price of the item: "))
    discount = float(input("Enter the discount percentage: "))

    # call the function
    final_price = calculate_discount(original_price, discount)

    # print the result
    if discount >= 20:
        print(f"The final price after applying {discount}% discount is: {final_price:.2f}")
    else:
        print(f"No discount applied. Price remains:{final_price:.2f}")


