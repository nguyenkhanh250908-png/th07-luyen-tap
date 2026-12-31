#Vũ Thị Mai Lệ
def main():
    """Điều phối chương trình: chọn hạng, nhập hóa đơn, in kết quả.
    Hóa đơn là số nguyên; nếu âm thì báo không hợp lệ.

    Args:
        Không có.
    Returns:
        None: Chỉ đọc và hiển thị dữ liệu.
    """
    hang = chon_hang_the()
    tong_tien = int(input("Tổng hóa đơn (đồng): "))
    if tong_tien < 0:
        print("Hóa đơn không hợp lệ.")
    else:
        print("Phải trả:", tinh_tien_sau_giam(hang, tong_tien))


if __name__ == "__main__":
    main()
