def recursive_sum(numbers):
    if not numbers:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


numbers = list(map(int, input().split()))
print(recursive_sum(numbers))
