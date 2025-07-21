a1, b1, a2, b2 = map(int, input().split())

a1a2 = (b1 + b2) * max(a1, a2)
a1b2 = (b1 + a2) *  max(a1, b2)
b1a2 = (a1 + b2) * max(b1, a2)
b1b2 = (a1 + a2) * max(b1, b2)

if a1a2 <= a1b2 and a1a2 <= b1a2 and a1a2 <= b1b2:
    print(b1 + b2, max(a1, a2))
elif a1b2 <= a1a2 and a1b2 <= b1a2 and a1b2 <=b1b2:
    print(b1 + a2, max(a1, b2))
elif b1a2 <= a1a2 and b1a2 <= a1b2 and b1a2 <= b1b2:
    print(a1 + b2, max(b1, a2))
else:
    print(a1 + a2, max(b1, b2))