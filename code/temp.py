print ("Convert temperature")

print("is Celsius to Fahrenheit or Fahrenheit to Celsius? - cf or fc")

choice = input()

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

if choice == "cf":
    print("Enter the temperature in Celsius:")
    celsius = float(input())
    fahrenheit = celsius_to_fahrenheit(celsius)
    print(f"{celsius} degrees Celsius is equal to {fahrenheit} degrees Fahrenheit.")
elif choice == "fc":
    print("Enter the temperature in Fahrenheit:")
    fahrenheit = float(input())
    celsius = fahrenheit_to_celsius(fahrenheit)
    print(f"{fahrenheit} degrees Fahrenheit is equal to {celsius} degrees Celsius.")
else:
    print("Invalid choice. Please enter 'cf' for Celsius to Fahrenheit or 'fc' for Fahrenheit to Celsius.")
