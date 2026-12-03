def add_recursive(a, b):
    if b == 0:
        return a
    if b > 0:
        return add_recursive(a, b - 1) + 1
    return add_recursive(a, b + 1) - 1


numbers = list(map(int, __import__("sys").stdin.read().split()))
for index in range(0, len(numbers), 2):
    if index + 1 < len(numbers):
        print(add_recursive(numbers[index], numbers[index + 1]))
