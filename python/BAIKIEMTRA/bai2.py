n = int(input("Nhập số nguyên dương n: "))

tong = 0

# Tính tổng chữ số
while n > 0:
    tong += n % 10
    n //= 10

print("Tổng chữ số =", tong)

# Kiểm tra chia hết cho 3
if tong % 3 == 0:
    print("Tổng chữ số chia hết cho 3")
else:
    print("Tổng chữ số không chia hết cho 3")