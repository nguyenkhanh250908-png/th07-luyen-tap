#Nhâm Nguyễn Nam Khánh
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