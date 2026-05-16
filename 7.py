from itertools import permutations

s = input("Введите числа через пробел: ")
unique_numbers = sorted(set(s.split()))

for perm in permutations(unique_numbers):
    print(" ".join(perm))
