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

    if not gio_hang:
        print("Giỏ hàng hiện đang trống!")
        return 0

    for ma_mon, so_luong in gio_hang.items():

        for item in mon:

            if item["ma"] == ma_mon:

                thanh_tien = item["gia"] * so_luong

                print("Tên món:", item["ten"])
                print("Đơn giá:", item["gia"], "VNĐ")
                print("Số lượng:", so_luong)
                print("Thành tiền:", thanh_tien, "VNĐ")
                print("----------------------")

                tong_tien = tong_tien + thanh_tien
                break

    print("Tổng tiền:", tong_tien, "VNĐ")

    return tong_tien


def thanh_toan(tien_khach_dua):
    pass

if __name__ == "__main__":
    print("Đặt món căn tin")