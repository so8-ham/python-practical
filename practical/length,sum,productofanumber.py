n = int(input("Enter a Number: "))

# Find length
length = len(str(n))
print("Length:", length)

# Find sum of digits
temp = n
digit_sum = 0
while temp > 0:
    digit_sum += temp % 10
    temp //= 10

print("Sum:", digit_sum)


# Function to find product of digits
def getProduct(num):
    if num == 0:
        return 1
    return (num % 10) * getProduct(num // 10)


print("Product:", getProduct(n))

