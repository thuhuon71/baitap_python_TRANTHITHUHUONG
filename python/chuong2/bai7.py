# ax+b=0
a = int(input("nhap a:"))
b= int(input("nhap b:"))
if a==0 and b==0:
    print("pt vô số nghiệm")
elif a==0 and b!=0:
    print("pt vô nghiệm")
else:
    x = -b/a
    print ("pt có nghiệm x =:",x)