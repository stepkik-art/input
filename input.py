# Temperature Converter Program
# Your Name: stepkik
# Date:8/26/2025

# Print a welcome message
print("=== Temperature Converter ===")
print("Convert Celsius to Fahrenheit")
print()

# TODO: Get temperature in Celsius from user
# Hinj: us input ()
c_str = input("enter a temperature in celsius:")


# TODO: Convert the input string to a number
# Hint: Should you use int() or float()?
c= float(c_str)

# TODO: Calculate Fahrenheit
# Formula: F = C × 9/5 + 32
f = c * 9 / 5 + 32
# TODO: Display the result
# Show both the Celsius and Fahrenheit values
print(f"{c} degrees Celsius is {f} degrees Fahrenheit")

print ()
print("Thank you for using the Temperature Converter!")
