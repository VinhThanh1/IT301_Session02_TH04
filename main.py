"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    for index, member in enumerate(rows, start=1):
        print(f"{index}. {format_staff(member)}")


def view_menu(staff):
    """Chức năng 1: xem theo thứ tự gốc hoặc xếp hạng doanh số giảm dần."""
    if not staff:
        print(EMPTY)
        return

    while True:
        print("\n--- XEM BẢNG DOANH SỐ ---")
        print("1. Theo thứ tự trong bảng")
        print("2. Xếp hạng doanh số giảm dần")
        choice = input("Chọn: ").strip()

        if choice == "1":
            print_rows(staff)
            return
        if choice == "2":
            print_rows(ranking(staff))
            return
        print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    """Chức năng 2: cộng doanh số đơn mới hoặc xóa nhân viên nghỉ việc."""
    while True:
        print("\n--- CẬP NHẬT NHÂN VIÊN ---")
        print("1. Cộng doanh số đơn mới")
        print("2. Xóa nhân viên nghỉ việc")
        choice = input("Chọn: ").strip()

        if choice == "1":
            code = input("Nhập mã nhân viên: ")
            amount = input("Nhập doanh số đơn mới (triệu đồng): ")
            try:
                member = add_sales(staff, code, amount)
                print(f"Đã cập nhật: {format_staff(member)}")
                return
            except ValueError as error:
                print(f"Lỗi: {error}")
                return
        elif choice == "2":
            code = input("Nhập mã nhân viên cần xóa: ")
            try:
                member = remove_staff(staff, code)
                print(f"Đã xóa {member[0]} - {member[1]}. Còn {len(staff)} nhân viên.")
                return
            except ValueError as error:
                print(f"Lỗi: {error}")
                return
        else:
            print("Lựa chọn không hợp lệ.")


def stats_menu(staff):
    """Chức năng 4: đếm nhân viên đạt KPI hoặc tính doanh số trung bình."""
    if not staff:
        print(EMPTY)
        return

    while True:
        print("\n--- THỐNG KÊ ---")
        print("1. Đếm nhân viên đạt KPI")
        print("2. Doanh số trung bình")
        choice = input("Chọn: ").strip()

        if choice == "1":
            threshold = input("Nhập ngưỡng KPI (triệu đồng): ")
            try:
                count = count_kpi(staff, threshold)
                print(f"Đạt KPI {threshold.strip()} triệu: {count}/{len(staff)} nhân viên.")
                return
            except ValueError as error:
                print(f"Lỗi: {error}")