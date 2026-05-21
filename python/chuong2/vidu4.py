# viết chương trình nhập vào n phần tử, in ra lũy thừa 2 của dẫy số đó

a = []

n = int(input("Nhập số phần tử: "))

for i in range(n):
    k = int(input("Nhập phần tử thứ " + str(i) + ": "))
    a.append(k)

print("Lũy thừa 2 của dãy số là:")

for i in a:
    print(i ** 2, end=" ")