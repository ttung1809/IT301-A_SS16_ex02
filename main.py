"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()

    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-4): ").strip()

        if lua_chon == "1":
            thu_tu = boarding_order(passengers)
            if not thu_tu:
                print("Không còn khách chờ")
            else:
                for i, khach in enumerate(thu_tu, start=1):
                    print(f"{i}. {khach[0]} | {khach[1]} | ghế {khach[2]}")

        elif lua_chon == "2":
            ma_ve = input("Mã vé: ")
            nhom = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            ghe = input("Ghế: ")
            try:
                ma_da_check_in = check_in(passengers, ma_ve, nhom, ghe)
            except ValueError as loi:
                print(f"Lỗi: {loi}")
            else:
                print(f"Đã check-in {ma_da_check_in}")

        elif lua_chon == "3":
            so_khach = input("Số khách: ")
            try:
                ds_ma_ve = board(passengers, so_khach)
            except ValueError as loi:
                print(f"Lỗi: {loi}")
            else:
                print("Mời lên máy bay: " + ", ".join(ds_ma_ve))

        elif lua_chon == "4":
            print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
