#BT: Tạo các hàm tính SHCN, SHV, chu vi HCN, SHTròn
import math

def dien_tich_HCN(chieu_dai, chieu_rong):
    return chieu_dai * chieu_rong

def chu_vi_HCN(chieu_dai, chieu_rong):
    return 2 * (chieu_dai + chieu_rong)

def dien_tich_HV(canh):
    return canh * canh

def dien_tich_HT(ban_kinh):
    return math.pi * ban_kinh ** 2

print("SHCN:", dien_tich_HCN(5, 3))