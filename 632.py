def create_square_list(n):
    return [number ** 2 for number in range(1, n + 1)]


n = int(input())
print(create_square_list(n))
