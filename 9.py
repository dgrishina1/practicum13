from itertools import combinations

s = input()
K = int(input())

numbers = sorted(set(s.split()))

for combo in combinations(numbers, K):
    print(list(combo))
