# Repository n10python – Hai bài Python

Kho lưu trữ gồm hai bài: mô phỏng bảng điều khiển xe và quản lý cấu hình ứng dụng bằng JSON. Mỗi bài có notebook để học/kiểm tra từng bước, tệp Python chạy độc lập, và dữ liệu mẫu để xem trực tiếp.

## Cấu trúc tệp

| Tệp | Nội dung |
|---|---|
| `051207020740_Bai_cuoi_ky_Xe.ipynb` | Notebook bài cuối kỳ Xe, có giải thích dữ liệu, các bước xử lý, kiểm thử và menu `main()` |
| `bai_cuoi_ky_xe.py` | Chương trình Xe chạy độc lập bằng Python; menu được gọi khi chạy tệp |
| `du_lieu_mo_phong.json` | 5 bộ dữ liệu mô phỏng được sinh với MSSV làm seed, kèm cảnh báo dự kiến |
| `051207020740_Bai_tap_lon_18_JSON.ipynb` | Notebook bài tập lớn đề 18, có giải thích từng khóa JSON, đọc/ghi, kiểm thử và menu `main()` |
| `bai_tap_lon_json.py` | Ứng dụng Góc học tập chạy độc lập; cấu hình được lưu ở tệp JSON cạnh chương trình |
| `cau_hinh.json` | Cấu hình mẫu ban đầu cho ứng dụng JSON |
| `cac_ca_kiem_thu.json` | 5 tình huống kiểm thử dữ liệu JSON và kết quả mong đợi |

## Bài 1 – Mô phỏng bảng điều khiển xe

### Dữ liệu đầu vào

- `toc_do`: tốc độ xe, từ 0 đến 300 km/h; cảnh báo khi lớn hơn 120 km/h.
- `nhien_lieu`: phần trăm nhiên liệu, từ 0 đến 100; cảnh báo khi nhỏ hơn 15%.
- `nhiet_do`: nhiệt độ động cơ, từ -40 đến 160 °C; cảnh báo khi lớn hơn 105 °C.

Mỗi lần cập nhật hợp lệ tăng thời gian mô phỏng một phút. Mỗi cảnh báo trừ 5 điểm từ 100 điểm ban đầu. Một mốc có thể phát sinh nhiều cảnh báo.

### Dữ liệu mô phỏng

Hàm `tao_du_lieu(mssv)` dùng `Random(mssv)` để tạo 5 mốc. Với seed `051207020740`, các mốc lần lượt là `(51, 26, 92)`, `(78, 21, 98)`, `(137, 17, 104)`, `(78, 6, 108)`, `(0, 81, 90)`. Ý nghĩa và cảnh báo của từng mốc được giải thích trong notebook và lưu ở `du_lieu_mo_phong.json`.

### Hàm `main()`

- `1`: chạy 5 mốc mô phỏng theo MSSV.
- `2`: nhập thủ công tốc độ, nhiên liệu và nhiệt độ; dữ liệu được kiểm tra trước khi cập nhật.
- `3`: xem trạng thái hiện tại và điểm an toàn.
- `4`: xem lịch sử cảnh báo.
- `0`: thoát.

### Chạy chương trình

```bash
python3 bai_cuoi_ky_xe.py
```

## Bài 2 – Quản lý cấu hình ứng dụng bằng JSON (Đề tài 18)

### Dữ liệu cấu hình

- `ten_nguoi_dung`: chuỗi từ 1 đến 40 ký tự in được; mặc định `Sinh viên`.
- `so_muc_hien_thi`: số nguyên từ 1 đến 5; mặc định `3`.
- `hien_thi_so_thu_tu`: boolean `true`/`false`; mặc định `true`.

Danh sách học tập có 5 mục: biến và kiểu dữ liệu; câu lệnh điều kiện; vòng lặp; hàm Python; đọc/ghi JSON.

### Hàm `main()`

Khi mở chương trình, cấu hình được đọc và áp dụng. Menu gồm:

- `1`: xem cấu hình hiện tại.
- `2`: đổi tên người dùng.
- `3`: đổi số mục hiển thị.
- `4`: bật/tắt đánh số thứ tự.
- `0`: thoát.

Các thay đổi chỉ được áp dụng sau khi dữ liệu hợp lệ và lưu thành công. Tệp `bai_tap_lon_json.py` sử dụng `cau_hinh.json` nằm cạnh tệp chương trình để cấu hình còn tồn tại sau khi đóng và mở lại ứng dụng.

### Chạy chương trình

```bash
python3 bai_tap_lon_json.py
```

## Lưu ý khi chạy notebook

Trong mỗi notebook, các ô mô phỏng và kiểm thử có thể chạy lần lượt từ trên xuống. Ô menu có dòng `# main()` được để tắt mặc định để notebook không tự dừng chờ nhập dữ liệu. Khi muốn dùng menu, bỏ dấu `#` ở dòng đó rồi chạy ô. Notebook JSON ban đầu dùng thư mục tạm cho cấu hình trong phiên notebook; bản `.py` độc lập dùng `cau_hinh.json` cạnh chương trình để lưu lâu dài.

