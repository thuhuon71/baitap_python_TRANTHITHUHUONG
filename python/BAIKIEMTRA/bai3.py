n = int(input("Nhập số nguyên dương n: "))

tich = 1

# Tính tích các chữ số
while n > 0:
    tich *= n % 10
    n //= 10

print("Tích các chữ số =", tich)

# Kiểm tra điều kiện
if tich % 2 == 0 and tich > 20:
    print("Tích là số chẵn và lớn hơn 20")
else:
    print("Không thỏa điều kiện")