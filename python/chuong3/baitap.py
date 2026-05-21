# cho dẫy a = [1,2,3] b= [4,5,6] viết chương trình đưa ra kết quả dãy c=[1,2,3,4,5,6]

def gop_day(day1, day2):
    """Hàm gộp hai dãy lại với nhau"""
    return day1 + day2

# Chương trình chính
a = [1, 2, 3]
b = [4, 5, 6]

c = gop_day(a, b)
print("Dãy c =", c)