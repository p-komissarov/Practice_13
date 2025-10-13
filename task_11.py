def is_prime(num) -> bool: 

    if num < 2:
        return False
     
    for div in range(2, int(num**0.5) + 1): 
        if num % div == 0: 
            return False 
        
    return True

N = int(input().strip())

for num in range(1, N + 1):
    if is_prime(num):
        print(num, end=" ")


