def sol(a, b, c):
    if a == 0 and b == c * c:
        return 'MANY SOLUTIONS'
    if c < 0:
        return 'NO SOLUTION'
    if a != 0:
        x = (c * c - b) / a
        if x % 1 == 0:
            if a * x + b >= 0:
                return int(x)
    return 'NO SOLUTION'

a_inp = int(input())
b_inp = int(input())
c_inp = int(input())

print(sol(a_inp, b_inp, c_inp))

