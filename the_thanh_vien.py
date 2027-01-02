def gioi_thieu_hang_the():
    """Hiển thị phí thành viên và mức giảm giá.
    Hạng A: 200.000 đồng/năm, giảm 25%.
    Hạng B: 100.000 đồng/năm, giảm 10%.

    Args:
        Không có.
    Returns:
        None: Chỉ hiển thị thông tin.
    """
    print("Hạng A: 200.000 đồng/năm, giảm 25%")
    print("Hạng B: 100.000 đồng/năm, giảm 10%")


def chon_hang_the():
    """Gọi gioi_thieu_hang_the() rồi cho người dùng chọn hạng A hoặc B.

    Args:
        Không có.
    Returns:
        str: "A" hoặc "B".
    """
    gioi_thieu_hang_the()
    hang = input("Mời chọn hạng thẻ A hoặc B: ").upper()
    while hang != "A" and hang != "B":
        print("Hạng thẻ không hợp lệ! Vui lòng chọn lại.")
        hang = input("Mời chọn lại hạng thẻ A hoặc B: ").upper()
    return hang

def tinh_tien_sau_giam(hang, tong_tien):
    """Tính tiền hóa đơn sau giảm giá.

    Args:
        hang (str): "A" giảm 25%, "B" giảm 10%.
        tong_tien (int): Tổng hóa đơn không âm, đơn vị đồng.
    Returns:
        int: Số tiền phải trả, làm tròn đến đồng.
    """
    if hang == "A":
        ty_le = 0.25
    else:
        ty_le = 0.10
    return round(tong_tien * (1 - ty_le))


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
