import sys
import timeit

QUY_DAU_CA = 2000000
DU_LIEU_MAU = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    return [gd[:] for gd in DU_LIEU_MAU]


def make_big_book(n):
    return [[f"GD{chi_so + 1:03d}", "THU" if chi_so % 3 else "CHI", 1000 + chi_so % 7 * 500] for chi_so in range(n)]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    so_du = QUY_DAU_CA
    chi_so = 0
    while chi_so < len(book):
        if book[chi_so][1] == "THU":
            so_du += book[chi_so][2]
        else:
            so_du -= book[chi_so][2]
        chi_so += 1
    return so_du


def running_balances(book):
    so_du = QUY_DAU_CA
    ds_so_du = []
    chi_so = 0
    while chi_so < len(book):
        if book[chi_so][1] == "THU":
            so_du += book[chi_so][2]
        else:
            so_du -= book[chi_so][2]
        ds_so_du.append(so_du)
        chi_so += 1
    return ds_so_du


def next_code(book):
    return f"GD{len(book) + 1:03d}"


def add_tx(book, kind_text, amount_text):
    loai = kind_text.strip().upper()
    if loai != "THU" and loai != "CHI":
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")

    try:
        so_tien = int(amount_text.strip())
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên dương")

    if so_tien <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    so_du_hien_tai = balance(book)
    if loai == "CHI" and so_tien > so_du_hien_tai:
        raise ValueError(f"Không đủ tiền trong quỹ: số dư {money(so_du_hien_tai)}")

    gd_moi = [next_code(book), loai, so_tien]
    book.append(gd_moi)
    return gd_moi


def totals(book):
    tong_thu = 0
    tong_chi = 0
    chi_so = 0
    while chi_so < len(book):
        if book[chi_so][1] == "THU":
            tong_thu += book[chi_so][2]
        else:
            tong_chi += book[chi_so][2]
        chi_so += 1
    return tong_thu, tong_chi, QUY_DAU_CA + tong_thu - tong_chi


def top_expenses(book, k):
    if k <= 0:
        return []
    ds_chi = []
    chi_so = 0
    while chi_so < len(book):
        if book[chi_so][1] == "CHI":
            ds_chi.append(book[chi_so])
        chi_so += 1
    ds_chi_sx = sorted(ds_chi, key=lambda giao_dich: giao_dich[2], reverse=True)
    ket_qua = []
    chi_so = 0
    while chi_so < len(ds_chi_sx) and chi_so < k:
        ket_qua.append(ds_chi_sx[chi_so])
        chi_so += 1
    return ket_qua


def benchmark(sizes, number=10):
    ket_qua = []
    chi_so = 0
    while chi_so < len(sizes):
        kich_co = sizes[chi_so]
        so_quy = make_big_book(kich_co)
        tg = timeit.timeit(lambda: balance(so_quy), number=number) * 1000 / number
        kich_thuoc = sys.getsizeof(so_quy)
        ket_qua.append((kich_co, tg, kich_thuoc))
        chi_so += 1
    return ket_qua
