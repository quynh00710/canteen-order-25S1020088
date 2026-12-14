PHI_DONG_GOI = 9000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}

def them_vao_gio(ma_mon, so_luong):
    
    if so_luong <= 0:
        print("Số lượng phải lớn hơn 0")
        return False

    for item in mon:

        if item["ma"] == ma_mon:
            so_luong_hien_tai = gio_hang.get(ma_mon, 0)
            tong_so_luong = so_luong_hien_tai + so_luong

            if tong_so_luong > item["con_lai"]:
                print("Vượt quá số lượng tồn kho")
                return False
            
            gio_hang[ma_mon] = tong_so_luong
            print("Thêm món vào giỏ hàng thành công")
            return True

    print("Mã món không tồn tại")
    return False

def xem_gio_hang():
    tong_tien = 0

    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                thanh_tien = item["gia"] * so_luong

                print("Tên món:", item["ten"])
                print("Số lượng:", so_luong)
                print("Thành tiền:", thanh_tien)
                print("----------------------")

                tong_tien += thanh_tien
                break

    print("Tổng tiền:", tong_tien)

    return tong_tien

def thanh_toan(tien_khach_dua):
    tong_tien = xem_gio_hang()
    tien_phai_tra = tong_tien + PHI_DONG_GOI

    if not gio_hang:
        return -1

    if tien_khach_dua < tien_phai_tra:
        return -1

    tien_thua = tien_khach_dua - tien_phai_tra

    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                item["con_lai"] -= so_luong
                break

    gio_hang.clear()

    print("Tổng tiền phải trả:", tien_phai_tra)
    print("Tiền thừa:", tien_thua)

    return tien_thua

if __name__ == "__main__":
    print("Đặt món căn tin")