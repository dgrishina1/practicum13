from itertools import combinations

s = input("Введите числа через пробел: ")
numbers = sorted(set(s.split()))

print(set())

for r in range(1, len(numbers) + 1):
    for combo in combinations(numbers, r):
        print(set(combo))
