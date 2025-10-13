SET = {1, 3, 4, 8, 9}

def numbers_in_range(A, B):

    if B < A:
        A, B = B, A

    for number in range(A, B + 1):
        number_str = str(abs(number))
        if all(i in map(str, SET) for i in number_str):
            print(number, end=" ")
        
numbers_in_range(-10, -30)

