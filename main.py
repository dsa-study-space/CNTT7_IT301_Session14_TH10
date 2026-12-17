"""Chương trình menu dòng lệnh hồ sơ bồi thường Bảo Việt. Chạy: python main.py"""
from ho_so_trung import make_claims, duplicates_fast, add_claim, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BẢO VIỆT - HỒ SƠ BỒI THƯỜNG =====")
    print("1. Xem số hồ sơ")
    print("2. Nhận hồ sơ mới")
    print("3. Danh sách hồ sơ trùng")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    claims = make_claims()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            print(f"Đang có {len(claims)} hồ sơ.")
        elif choice == "2":
            line = input("CCCD;ngày;số tiền: ")
            try:
                code = add_claim(claims, line)
                print(f"Đã nhận hồ sơ {code}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            pairs = duplicates_fast(claims)
            if not pairs:
                print("Không có hồ sơ trùng.")
            else:
                for dup, orig in pairs:
                    print(f"{dup} trùng {orig}")
        elif choice == "4":
            print("n | bản cũ (ms) | bản mới (ms)")
            for n, t_slow, t_fast in benchmark(SIZES):
                print(f"{n} | {t_slow:.1f} | {t_fast:.2f}")
        elif choice == "5":
            print("Đã chuyển danh sách cho bộ phận thẩm định. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
