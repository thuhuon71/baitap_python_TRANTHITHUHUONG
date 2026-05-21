a = int(input("Nhập a > 0: "))
b = int(input("Nhập b > 0: "))
c = int(input("Nhập c > 0: "))

tong = a + b + c

# Đếm số chữ số chẵn của tổng
dem_chan = 0
for ch in str(tong):
    if int(ch) % 2 == 0:
        dem_chan += 1

print(f"Tổng {a} + {b} + {c} = {tong}")
print(f"Số chữ số chẵn trong tổng = {dem_chan}")