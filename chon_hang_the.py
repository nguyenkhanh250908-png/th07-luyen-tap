# Nguyễn Thị Hậu
def chon_hang_the():
    """Cho người dùng chọn hạng thẻ thành viên A hoặc B.

    Args:
        Không có tham số đầu vào.

    Returns:
        str: Hạng thẻ được chọn, chỉ nhận giá trị "A" hoặc "B".
    """
    hang = input("Mời chọn hạng thẻ A hoặc B: ").upper()

    while hang != "A" and hang != "B":
        print("Hạng thẻ không hợp lệ! Vui lòng chọn lại.")
        hang = input("Mời chọn lại hạng thẻ A hoặc B: ").upper()

    return hang
#CHẠY THỬ HÀM ĐỘC LẬP
""" 
if __name__ == "__main__":
    ket_qua = chon_hang_the()
    print("Hạng thẻ bạn đã chọn:", ket_qua)"""