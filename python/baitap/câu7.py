def kt_nt(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: return False
    return True

n = int(input("n = "))
a = [int(input()) for _ in range(n)]
tong = sum(x for x in a if kt_nt(x))

print("Tổng =", tong)
if tong % 2 == 1 and tong > 50:
    print("Thỏa mãn (lẻ và >50)")
else:
    print("Không thỏa mãn")