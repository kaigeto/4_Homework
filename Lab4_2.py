import math

def prime_generator():
    num = 2

    while True:
        is_prime = True

        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
        num += 1

print("Первые 30 простых чисел:")
gen = prime_generator()
for _ in range(30):
    print(next(gen))