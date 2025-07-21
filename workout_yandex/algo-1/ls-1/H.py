a = int(input())
b = int(input())
n = int(input())
m = int(input())

first_min = n + a * (n - 1)
first_max = n + a * (n + 1)
second_min = m + b * (m - 1)
second_max = m + b * (m + 1)
if first_max < second_min or second_max < first_min:
    print(-1)
else:
    print(max(first_min, second_min), min(second_max,first_max))