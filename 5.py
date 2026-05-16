def find_primes(limit):
    if limit <= 2:
        return set()
    
    numbers = set(range(2, limit))
    
    for num in range(2, int(limit ** 0.5) + 1):
        if num in numbers:
            bad = set(range(num * num, limit, num))
            numbers -= bad
    
    return numbers
