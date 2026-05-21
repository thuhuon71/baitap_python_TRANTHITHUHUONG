# nhập vài 1 dãy số ,tính tổng các chữ số chẵn có trong dãy số đó
n = int(input("Nhập số: "))

tong = 0

while n != 0:
    cs = n % 10      # lấy chữ số cuối

    if cs % 2 == 0:  # kiểm tra số chẵn
        tong += cs

    n = n // 10      # bỏ chữ số cuối

print("Tổng các chữ số chẵn là:", tong)