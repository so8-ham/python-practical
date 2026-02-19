import math

def is_prime(number):
    """Checks if a single number is prime."""
    if number <= 1:
        return False 
    
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            return False 
    return True  
def find_primes_in_range(m, n):
    """Finds all prime numbers between m and n (inclusive) and returns them in a list."""
    primes_list = []
    
    lower = min(m, n)
    upper = max(m, n)
    
    for num in range(lower, upper + 1):
        if is_prime(num):
            primes_list.append(num)
    return primes_list

# --- Example Usage ---
m = 10
n = 50
prime_numbers = find_primes_in_range(m, n)
print(f"Prime numbers between {m} and {n} are: {prime_numbers}")

# Example 2: with different order
m2 = 50
n2 = 1
prime_numbers2 = find_primes_in_range(m2, n2)
print(f"Prime numbers between {m2} and {n2} are: {prime_numbers2}")
