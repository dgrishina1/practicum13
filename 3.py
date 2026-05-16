sladkoezhkin = set(input().split())

n = int(input())

friends_favorites = set()

for _ in range(n):
    friends_favorites.update(input().split())

only_sladkoezhkin = sladkoezhkin - friends_favorites

print(len(only_sladkoezhkin))
