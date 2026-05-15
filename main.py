# FizzBuzz - imprime los numeros del 1 al 1000
for n in range(1, 1001):
    if n % 3 == 0 and n % 5 == 0:
        print("Fizzbuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)