# B1. Tạo 1 file có tên abcd.txt và ghi ra file dòng chữ:
# "Python xin chào các bạn"

obj = open("abcd.txt", "w", encoding="utf-8")

obj.write("Python xin chào các bạn")

obj.close()