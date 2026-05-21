#viết chương trình nhập vào n cột m hàng in ra ma trận vừa nhập

a = []

m = int(input("Nhập số hàng: "))
n = int(input("Nhập số cột: "))

for i in range(m):
    hang = []

    for j in range(n):
        x = int(input("Nhập phần tử a[" + str(i) + "][" + str(j) + "]: "))
        hang.append(x)

    a.append(hang)

print("Ma trận vừa nhập là:")

for i in a:
    for j in i:
        print(j, end=" ")
    print()