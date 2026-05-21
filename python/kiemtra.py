#nhập file input.txt gồm các kiểu dữ liệu chữ và dố .Lập trình output.txt gồm out_so.txt và out_chu.txt


def la_so(x):
    try:
        float(x)
        return True
    except:
        return False

# đọc file input
with open("input.txt", "r") as f:
    du_lieu = f.read().split()

danh_sach_so = []
danh_sach_chu = []

for item in du_lieu:
    if la_so(item):
        danh_sach_so.append(item)
    else:
        danh_sach_chu.append(item)

# in ra màn hình
print("Số:", danh_sach_so)
print("Chữ:", danh_sach_chu)