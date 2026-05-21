n = int(input("Nhập số lượng phần tử n: "))

tong = 0
dem = 0

for i in range(1, n + 1):
    x = float(input("Nhập số thứ " + str(i) + ": "))

    if x > 0 and x < 1000:
        tong = tong + x
        dem = dem + 1

if dem > 0:
    tbc = tong / dem
    print("Trung bình cộng =", tbc)
else:
    print("Không có số phù hợp")