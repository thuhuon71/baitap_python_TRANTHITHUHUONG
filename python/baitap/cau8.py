x = int(input("Nhập x > 0: "))
y = int(input("Nhập y > 0: "))
z = int(input("Nhập z > 0: "))

tich = x * y * z

# Đếm số chữ số
so_chu_so = len(str(tich))

# Tìm chữ số lớn nhất
chu_so_lon_nhat = max(str(tich))

print(f"Tích {x} * {y} * {z} = {tich}")
print(f"Số chữ số của tích = {so_chu_so}")
print(f"Chữ số lớn nhất trong tích = {chu_so_lon_nhat}")