from math import lcm

def common_multiples(A, B, N):
    
    count = 1
    least_common_multiple = lcm(A, B)
    
    while least_common_multiple * count <= N:
        print(least_common_multiple * count, end=" ")
        count += 1

common_multiples(3, 8, 60)
