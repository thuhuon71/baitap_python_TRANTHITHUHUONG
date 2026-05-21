# cho 1 dẫy a =[1,2,3] , b=[4.5.6] viết chương trình đưua ra kết quả dây c = [1,2,3,4,5,6]

a = [1, 2, 3]
b = [4, 5, 6]

c = []
for i in a:
    c.append(i)
for i in b:
    c.append(i)

print("Dãy c =", c)