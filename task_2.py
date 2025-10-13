def fibonacci(N):

    N = int(N.strip())

    a = 1
    b = 1

    for i in range(N):
        print(a, end=" ")
        a, b = b, a + b 

N = input("Введите число элементов: ")
fibonacci(N)

    