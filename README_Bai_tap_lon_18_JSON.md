# Bài tập lớn đề 18 – Quản lý cấu hình JSON

## Ba khóa dữ liệu

| Khóa | Kiểu và điều kiện | Mặc định | Tác động |
|---|---|---|---|
| `ten_nguoi_dung` | Chuỗi 1–40 ký tự in được | `Sinh viên` | Lời chào |
| `so_muc_hien_thi` | Số nguyên 1–5 | `3` | Số mục học tập |
| `hien_thi_so_thu_tu` | Boolean `true`/`false` | `true` | Đánh số hay gạch đầu dòng |

## Các hàm xử lý

- `kiem_tra_gia_tri`: kiểm tra từng khóa và kiểu dữ liệu.
- `nap_cau_hinh`: đọc JSON; khóa thiếu/sai dùng mặc định, tệp sai toàn bộ dùng cấu hình mặc định.
- `luu_cau_hinh`: kiểm tra rồi ghi tệp tạm và thay thế tệp chính.
- `hien_thi_ung_dung`: hiển thị lời chào và danh sách học tập.
- `khoi_dong`: đọc cấu hình, in thông báo và hiển thị ứng dụng.

## Menu `main()`

`1` xem cấu hình; `2` đổi tên; `3` đổi số mục; `4` bật/tắt đánh số; `0` thoát. Mỗi thay đổi được kiểm tra và chỉ lưu khi hợp lệ.

Notebook chứa 5 kiểm thử: sai kiểu, số mục ngoài khoảng, thiếu khóa, JSON sai cú pháp và JSON có dạng danh sách. Tệp `.py` độc lập lưu cấu hình vào `cau_hinh.json` cùng thư mục.

Chạy tệp bằng `python3 bai_tap_lon_json.py`. Trong notebook, bỏ dấu `#` trước `main()` để mở menu.
