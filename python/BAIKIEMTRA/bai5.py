m = int(input("Nhập m: "))
n = int(input("Nhập n: "))

tong = 0
temp = n

# Tính tổng chữ số của n
while temp > 0:
    tong += temp % 10
    temp //= 10

print("Tổng chữ số của n =", tong)

# Kiểm tra m có chia hết không
if m % tong == 0:
    print("m chia hết cho tổng chữ số của n")
else:
    print("m không chia hết cho tổng chữ số của n")