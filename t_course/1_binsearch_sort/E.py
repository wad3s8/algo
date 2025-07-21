a, b, c, d = map(float, input().split())

def bin_search():
    r = 10 ** 5
    l = -10 ** 5
    mid = (l + r) / 2
    while abs(r-l) >= 1e-8:
        mid = (l + r) / 2
        if a > 0:
            if a * mid ** 3 + b * mid * mid + c * mid + d < 0:
                l = mid
            else:
                r = mid
        else:
            if a * mid ** 3 + b * mid * mid + c * mid + d < 0:
                r = mid
            else:
                l = mid
    print(mid)

bin_search()

