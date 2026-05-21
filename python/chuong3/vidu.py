#nhập vào 1 sosos n hãy tính hàm ! của nó
def giaithua(n):
    gt = 1

    for i in range(1, n + 1):
        gt = gt * i

    return gt


n = int(input("Nhập n: "))

print("Giai thừa là:", giaithua(n))