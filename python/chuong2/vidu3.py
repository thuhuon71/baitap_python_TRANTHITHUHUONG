#nhập 1 dẫy số gồm n phần tử tính tổng dẫy số đó

# nhập 1 dãy số gồm n phần tử tính tổng dãy số đó

a = []
s = 0

n = int(input("Nhập số phần tử: "))

for i in range(n, n+1):
    k = int(input("Nhập phần tử thứ " + str(i) + ": "))
    a.append(k)

for i in a:
    s = s + i

print("Tổng của dãy số là:", s)
