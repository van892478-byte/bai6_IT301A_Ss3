from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

DS_CO = (20000, 40000, 80000)


def show_menu():
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    lua_chon = input("Chọn cách xem: ").strip()

    match lua_chon:
        case "1":
            ds_so_du = running_balances(book)
            chi_so = 0
            while chi_so < len(book):
                print(f"{format_tx(book[chi_so])} | số dư {money(ds_so_du[chi_so])}")
                chi_so += 1
        case "2":
            so_nhap = input("Số giao dịch: ").strip()
            if not so_nhap.isdigit() or int(so_nhap) <= 0:
                print("Lỗi: Số giao dịch phải là số nguyên dương")
                return
            so_luong = int(so_nhap)
            chi_so = len(book) - 1
            dem = 0
            while chi_so >= 0 and dem < so_luong:
                print(format_tx(book[chi_so]))
                chi_so -= 1
                dem += 1
        case _:
            print("Lựa chọn không hợp lệ.")


def add_menu(book):
    loai_nhap = input("Loại (THU/CHI): ")
    tien_nhap = input("Số tiền (đồng): ")
    try:
        gd_moi = add_tx(book, loai_nhap, tien_nhap)
        print(f"Đã ghi {gd_moi[0]}. Số dư: {money(balance(book))}")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def report_menu(book):
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    lua_chon = input("Chọn báo cáo: ").strip()

    match lua_chon:
        case "1":
            tong_thu, tong_chi, so_du = totals(book)
            print(f"Tổng thu: {money(tong_thu)} | Tổng chi: {money(tong_chi)} | Số dư: {money(so_du)}")
        case "2":
            ds_top = top_expenses(book, 3)
            if not ds_top:
                print("Chưa có khoản chi nào.")
            else:
                chi_so = 0
                while chi_so < len(ds_top):
                    print(f"{chi_so + 1}. {format_tx(ds_top[chi_so])}")
                    chi_so += 1
        case _:
            print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    ds_ket_qua = benchmark(DS_CO)
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    tg_truoc = None
    chi_so = 0
    while chi_so < len(ds_ket_qua):
        kich_co, tg, kich_thuoc = ds_ket_qua[chi_so]
        if tg_truoc is None:
            cot_tg = f"{tg:.2f}"
        else:
            ti_le = tg / tg_truoc if tg_truoc > 0 else 0.0
            cot_tg = f"{tg:.2f} (x{ti_le:.1f})"
        print(f"{kich_co} | {cot_tg} | {kich_thuoc}")
        tg_truoc = tg
        chi_so += 1


def main():
    so_quy = make_book()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        match lua_chon:
            case "1":
                view_menu(so_quy)
            case "2":
                add_menu(so_quy)
            case "3":
                report_menu(so_quy)
            case "4":
                benchmark_menu()
            case "5":
                print(f"Chốt ca với số dư {money(balance(so_quy))}. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
