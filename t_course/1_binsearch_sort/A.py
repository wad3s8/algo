def bin_search(arr, val):
    l, r = 0, len(arr)- 1
    while l < r:
        mid = (l + r) // 2
        if arr[mid] < val:
            l = mid +1
        else:
            r = mid
    if arr[l] == val:
        print("YES")
    else:
        print("NO")


n, k = map(int, input().split())

arr = list(map(int, input().split()))
k_arr = list(map(int, input().split()))

for req in k_arr:
    bin_search(arr, req)

