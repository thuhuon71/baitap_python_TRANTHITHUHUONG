a = int(input("Nhập a: "))
b = int(input("Nhập b: "))

tong = a + b

print("Tổng =", tong)

max = 0

# Tìm chữ số lớn nhất
while tong > 0:
    cs = tong % 10

    if cs > max:
        max = cs

    tong //= 10

print("Chữ số lớn nhất =", max)