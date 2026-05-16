N = int(input())

first_line = input()
first_courses = set(first_line.split())

result = first_courses

for i in range(N - 1):
    line = input()
    courses = set(line.split())
    result = result & courses

print(len(result))
