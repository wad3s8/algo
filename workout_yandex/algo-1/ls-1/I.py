a = int(input())
b = int(input())
c = int(input())
d = int(input())
e = int(input())

min_val = min(d, e)
max_val = max(d, e)

if min(a, b) <= min_val and max(a,b) <= max_val or min(a, c) <= min_val and max(a,c) <= max_val or min(c, b) <= min_val and max(c,b) <= max_val:
    print("YES")
else:
    print("NO")