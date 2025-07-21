import sys

n, k, m = map(int, sys.stdin.readline().split())

if k < m:
    print(0)
else:
    remainder = n
    cnt = 0
    k_m = k // m
    while remainder >= k:
        cnt += (remainder // k) * (k_m)
        remainder = remainder % k + (remainder // k) * (k % m)
    print(cnt)
