1. Mô tả bài toán

Xây dựng chương trình Python cho phép:

Nhập thu nhập 12 tháng trong năm

Tính tổng thu nhập năm

Tính thuế TNCN theo biểu thuế lũy tiến từng phần (đơn giản hóa)

Giả sử:

Giảm trừ gia cảnh: 11.000.000 đ/tháng

Không xét người phụ thuộc

Thu nhập tính thuế = Thu nhập – Giảm trừ

2. Mã nguồn Python
def nhap_thu_nhap_thang():
    thu_nhap = []
    for i in range(1, 13):
        tien = float(input(f"Nhập thu nhập tháng {i}: "))
        thu_nhap.append(tien)
    return thu_nhap


def tinh_thue(thu_nhap_tinh_thue):
    if thu_nhap_tinh_thue <= 0:
        return 0
    elif thu_nhap_tinh_thue <= 60_000_000:
        return thu_nhap_tinh_thue * 0.05
    elif thu_nhap_tinh_thue <= 120_000_000:
        return thu_nhap_tinh_thue * 0.10
    else:
        return thu_nhap_tinh_thue * 0.15


def quyet_toan_nam(thu_nhap):
    tong_thu_nhap = sum(thu_nhap)
    giam_tru = 11_000_000 * 12
    thu_nhap_tinh_thue = tong_thu_nhap - giam_tru
    thue = tinh_thue(thu_nhap_tinh_thue)

    return {
        "Tổng thu nhập năm": tong_thu_nhap,
        "Thu nhập tính thuế": thu_nhap_tinh_thue,
        "Thuế phải nộp": thue
    }


if __name__ == "__main__":
    ds_thu_nhap = nhap_thu_nhap_thang()
    ket_qua = quyet_toan_nam(ds_thu_nhap)

    print("\n--- KẾT QUẢ QUYẾT TOÁN ---")
    for k, v in ket_qua.items():
        print(f"{k}: {v:,.0f} VND")

3. Thiết kế dữ liệu kiểm thử (Test Case)
Test Case	Thu nhập 12 tháng (triệu)	Mô tả
TC01	10,10,…,10	Thu nhập thấp, không đóng thuế
TC02	15,15,…,15	Có thu nhập chịu thuế
TC03	30,30,…,30	Thu nhập cao
TC04	0,0,…,0	Không có thu nhập
4. Thực hiện kiểm thử & kết quả
🔹 Test Case 01

Input:
12 tháng × 10.000.000 đ

Kết quả:

Tổng thu nhập: 120.000.000

Giảm trừ: 132.000.000

Thu nhập tính thuế: -12.000.000

Thuế phải nộp: 0 đ


🔹 Test Case 02

Input:
12 tháng × 15.000.000 đ

Kết quả:

Tổng thu nhập: 180.000.000

Thu nhập tính thuế: 48.000.000

Thuế phải nộp: 2.400.000



🔹 Test Case 03

Input:
12 tháng × 30.000.000 đ

Kết quả:

Tổng thu nhập: 360.000.000

Thu nhập tính thuế: 228.000.000

Thuế phải nộp: 34.200.000



🔹 Test Case 04

Input:
12 tháng × 0

Kết quả:

Thuế phải nộp: 0


5. Kết luận

Chương trình đáp ứng chức năng 3 & 4

Dữ liệu test bao phủ các trường hợp:

Không thu nhập

Thu nhập thấp

Thu nhập trung bình

Thu nhập cao

Kết quả kiểm thử đạt yêu cầu