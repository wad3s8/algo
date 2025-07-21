from math import sqrt
c = float(input())

def bin_search(c):
    l = 0
    r = 10**5
    mid = (l + r) / 2
    while abs((mid * mid + sqrt(mid + 1)) - c) >= 10**-6:
        mid = (r + l) / 2
        if mid * mid + sqrt(mid + 1) <= c:
            l = mid
        else:
            r = mid
    print(mid)

bin_search(c)
