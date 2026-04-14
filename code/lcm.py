print("Find the least common multiple and the lowest common factor of 3 numbers")

def least_common_multiple(a, b, c):
    lcm = max(a, b, c)
    while True:
        if lcm % a == 0 and lcm % b == 0 and lcm % c == 0:
            return lcm
        lcm += 1

def lowest_common_factor(a, b, c):
    lcf = 2
    while True:
        if a % lcf == 0 and b % lcf == 0 and c % lcf == 0:
            return lcf
        lcf += 1

print("Enter the first number:")
num1 = int(input())
print("Enter the second number:")   
num2 = int(input())
print("Enter the third number:")
num3 = int(input())

lcm_result = least_common_multiple(num1, num2, num3)

print(f"The least common multiple of {num1}, {num2}, and {num3} is: {lcm_result}")

lcf_result = lowest_common_factor(num1, num2, num3)

print(f"The lowest common factor of {num1}, {num2}, and {num3} is: {lcf_result}")