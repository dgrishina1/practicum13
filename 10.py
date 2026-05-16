from itertools import combinations

def sum_three(nums):
    result = set()
    n = len(nums)
    
    for a, b, c in combinations(range(n), 3):
        if nums[a] + nums[b] + nums[c] == 0:
            triplet = tuple(sorted([nums[a], nums[b], nums[c]]))
            result.add(triplet)
    
    output = []
    for t in result:
        output.append(list(t))
    return output

print(sum_three([-1, 0, 1, 2, -1, -4]))



