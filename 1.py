numbers = list(map(int, input().split()))
one_number = int(input())

all_numbers = set(numbers)

unique_numbers = set()
for num in numbers:
    if numbers.count(num) == 1:
        unique_numbers.add(num)

repeating_numbers = all_numbers - unique_numbers

if one_number in repeating_numbers:
    print("Да")
else:
    print("Нет")
