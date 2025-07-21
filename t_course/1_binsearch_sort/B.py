def bin_search(arr, val):
    l = 0
    r = len(arr) - 1
    while l < r:
        mid = (l + r + 1) // 2
        if arr[mid] <= val:
            l = mid
        else:
            r = mid - 1
    return l

n, k = map(int, input().split())
a = list(map(int, input().split()))
k_arr = list(map(int, input().split()))

for i in k_arr:
    res = bin_search(a, i)
    if res ==  len(a) - 1:
        print(a[res])
    else:
        if abs(i - a[res]) > abs(i - a[res + 1]):
            print(a[res + 1])
        else:
            print(a[res])
