"""Chương trình menu dòng lệnh tiền điện tổ dân phố. Chạy: python main.py"""
from tien_dien import TIERS, make_customers, money, usage, bill, breakdown, total_bill, top_user, update_reading


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def view_menu(customers):
    """Chức năng 1, menu phụ: 1 mọi hộ "<mã> | <tên> | <kWh> kWh | <tiền>"; 2 chi tiết từng bậc của một hộ."""
    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        for customer in customers:
            kwh = usage(customer)
            print(f"{customer[0]} | {customer[1]} | {kwh} kWh | {money(bill(kwh, TIERS))}")
        return
    if choice == "2":
        code = input("Mã khách hàng: ").strip().upper()
        customer = next((item for item in customers if item[0].upper() == code), None)
        if customer is None:
            print(f"Lỗi: Không có khách hàng {code}")
            return
        details = breakdown(usage(customer), TIERS)
        if not details:
            print("Tháng này không dùng điện.")
            return
        for level, kwh, amount in details:
            print(f"Bậc {level}: {kwh} kWh = {money(amount)}")
        return
    print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    customers = make_customers()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            return
        if choice == "1":
            view_menu(customers)
        elif choice == "2":
            code = input("Mã khách hàng: ").strip()
            reading = input("Chỉ số mới: ").strip()
            try:
                customer = update_reading(customers, code, reading)
                kwh = usage(customer)
                print(f"Đã ghi {customer[0]}: {kwh} kWh, {money(bill(kwh, TIERS))}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            print(f"Tổng tiền điện cả tổ: {money(total_bill(customers, TIERS))}")
        elif choice == "4":
            customer = top_user(customers)
            if customer is None:
                print("Chưa có dữ liệu hộ gia đình.")
            else:
                print(f"Dùng nhiều nhất: {customer[0]} - {customer[1]} ({usage(customer)} kWh)")
        elif choice == "5":
            print("Đã chốt sổ ghi điện. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
