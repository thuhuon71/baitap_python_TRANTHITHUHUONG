#sd while để tính tổng số từ 1->n(  n là số nguyên dương nhập từ bàn phím)
n = int(input("nhap n:"))
tong = 0
i = 1
while i<= n :
    tong = tong +i
    i = i+1
print("tổng là :", tong)