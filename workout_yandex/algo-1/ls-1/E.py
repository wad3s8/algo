from math import ceil

def solve(k1, m, k2, p2, n2):
    cnt_flat = ceil(k2 / (n2 + m * (p2 - 1)))
    cnt_n1 = ceil(k1 / cnt_flat)
    return ceil(cnt_n1/m), cnt_n1%m


k1_inp, m_inp, k2_inp, p2_inp, n2_inp = map(int, input().split())
print(*solve(k1_inp, m_inp, k2_inp, p2_inp, n2_inp))



