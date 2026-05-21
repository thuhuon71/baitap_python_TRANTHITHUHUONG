#giai phương trình ax+b=0 với a,b nhập từ bàn phím 
a = int(input("nhap a:"))
b= int(input("nhap b:"))
if a==0:
    if b==0:
            print("pt vô số nghiệm")
    else:
            print("pt vô nghiệm")
else:
       x = -b/a
       print ("pt có nghiệm x =:",x)
       