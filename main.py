"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shop = Shop()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            print(f"Công thức: {shop.formula}")
            for code, name, price, promo in promo_prices(shop):
                print(f"{code} | {name} | {money(price)} -> {money(promo)}")
        elif choice == "2":
            try:
                formula = set_formula(shop, input("Công thức: "))
                print(f"Đã áp dụng: {formula}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                method = input("Chọn giải pháp (1-2): ").strip()
                if method not in ("1", "2"):
                    print("Lựa chọn không hợp lệ.")
                    continue
                formula = input("Công thức: ")
                price_text = input("Giá gốc: ").strip()
                if not price_text.isdigit():
                    raise ValueError("Giá gốc phải là số nguyên không âm")
                evaluator = eval_v1 if method == "1" else eval_v2
                print(f"Kết quả: {money(evaluator(formula, int(price_text)))}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, v1_ms, v2_ms in benchmark(SIZES):
                print(f"{n} | {v1_ms:.1f} | {v2_ms:.1f}")
        elif choice == "5":
            print("Đã lưu công thức. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
