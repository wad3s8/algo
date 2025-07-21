import sys
n = int(input())

def query(x):
    print(x)
    sys.stdout.flush()
    return input()

def bin_search(arr):
    l = 0
    r = len(arr) - 1
    while l < r:
        mid = (l + r + 1) // 2
        if query(arr[mid]) == '>=':
            l = mid
        else:
            r = mid - 1
    print(f'! {arr[l]}')

a = list(range(1, n+1))
bin_search(a)