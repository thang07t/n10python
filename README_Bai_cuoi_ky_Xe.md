# Bài cuối kỳ – Mô phỏng bảng điều khiển xe

## Các dữ liệu

| Dữ liệu | Kiểu | Miền hợp lệ | Điều kiện cảnh báo |
|---|---|---|---|
| `toc_do` | số | 0–300 km/h | lớn hơn 120 km/h |
| `nhien_lieu` | số | 0–100% | nhỏ hơn 15% |
| `nhiet_do` | số | -40–160 °C | lớn hơn 105 °C |

`thoi_gian` tăng một phút sau mỗi lần cập nhật hợp lệ. `canh_bao` chứa cảnh báo của mốc hiện tại; `lich_su_canh_bao` lưu các mốc đã xảy ra cảnh báo. Mỗi cảnh báo trừ 5 điểm, điểm tối thiểu là 0.

## 5 mốc mô phỏng theo seed MSSV `051207020740`

| Mốc | Tốc độ | Nhiên liệu | Nhiệt độ | Cảnh báo |
|---:|---:|---:|---:|---|
| 1 | 51 | 26 | 92 | Không |
| 2 | 78 | 21 | 98 | Không |
| 3 | 137 | 17 | 104 | Quá tốc độ |
| 4 | 78 | 6 | 108 | Sắp hết nhiên liệu; Động cơ quá nhiệt |
| 5 | 0 | 81 | 90 | Không |

## Menu `main()`

`1` chạy dữ liệu theo MSSV; `2` nhập tay ba thông số; `3` xem trạng thái và điểm; `4` xem lịch sử cảnh báo; `0` thoát.

Chạy tệp độc lập bằng `python3 bai_cuoi_ky_xe.py`. Trong notebook, bỏ dấu `#` trước `main()` để mở menu.
