import json
import tempfile
from pathlib import Path

TEP_CAU_HINH = Path(__file__).resolve().with_name("cau_hinh.json")
TEN_TOI_DA = 40
MUC_HOC_TAP = (
    "Ôn tập biến và kiểu dữ liệu",
    "Luyện câu lệnh điều kiện",
    "Làm bài tập về vòng lặp",
    "Viết một hàm Python",
    "Đọc và ghi tệp JSON",
)
CAU_HINH_MAC_DINH = {
    "ten_nguoi_dung": "Sinh viên",
    "so_muc_hien_thi": 3,
    "hien_thi_so_thu_tu": True,
}

def kiem_tra_gia_tri(khoa, gia_tri):
    if khoa == "ten_nguoi_dung":
        if not isinstance(gia_tri, str):
            raise ValueError("Tên người dùng phải là chuỗi")
        gia_tri = gia_tri.strip()
        if not 1 <= len(gia_tri) <= TEN_TOI_DA or not gia_tri.isprintable():
            raise ValueError(f"Tên phải có từ 1 đến {TEN_TOI_DA} ký tự in được")

    elif khoa == "so_muc_hien_thi":
        # Kiểm tra kiểu chính xác vì bool là kiểu con của int trong Python.
        if type(gia_tri) is not int or not 1 <= gia_tri <= len(MUC_HOC_TAP):
            raise ValueError(f"Số mục phải là số nguyên từ 1 đến {len(MUC_HOC_TAP)}")

    elif khoa == "hien_thi_so_thu_tu":
        if type(gia_tri) is not bool:
            raise ValueError("Tùy chọn đánh số phải là true hoặc false trong JSON")

    return gia_tri


def nap_cau_hinh(duong_dan):
    """Đọc JSON rồi thay riêng từng tùy chọn thiếu hoặc sai bằng mặc định."""
    cau_hinh = CAU_HINH_MAC_DINH.copy()
    try:
        with duong_dan.open(encoding="utf-8") as tep:
            du_lieu = json.load(tep)
    except FileNotFoundError:
        return cau_hinh, [f"Chưa có {duong_dan.name}. Dùng cấu hình mặc định."]
    except (OSError, ValueError, RecursionError):
        return cau_hinh, [f"Lỗi đọc {duong_dan.name}. Dùng cấu hình mặc định."]

    if not isinstance(du_lieu, dict):
        return cau_hinh, ["Tệp phải chứa đối tượng JSON. Dùng cấu hình mặc định."]

    thong_bao = []
    for khoa in CAU_HINH_MAC_DINH:
        if khoa not in du_lieu:
            thong_bao.append(f"Thiếu tùy chọn {khoa}. Đang dùng giá trị mặc định.")
            continue
        try:
            cau_hinh[khoa] = kiem_tra_gia_tri(khoa, du_lieu[khoa])
        except ValueError as loi:
            thong_bao.append(f"{loi}. Đang dùng giá trị mặc định cho {khoa}.")

    return cau_hinh, thong_bao

def luu_cau_hinh(cau_hinh, duong_dan):
    """Ghi xong tệp tạm rồi mới thay thế tệp cấu hình."""
    cau_hinh_hop_le = {
        khoa: kiem_tra_gia_tri(khoa, cau_hinh[khoa])
        for khoa in CAU_HINH_MAC_DINH
    }
    duong_dan_tam = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=duong_dan.parent,
            prefix=f".{duong_dan.name}.", suffix=".tmp", delete=False,
        ) as tep_tam:
            duong_dan_tam = Path(tep_tam.name)
            json.dump(cau_hinh_hop_le, tep_tam, ensure_ascii=False, indent=4)
            tep_tam.write("\n")
        duong_dan_tam.replace(duong_dan)
        duong_dan_tam = None
    finally:
        if duong_dan_tam is not None:
            duong_dan_tam.unlink(missing_ok=True)

def hien_thi_ung_dung(cau_hinh):
    print("\n--- GÓC HỌC TẬP ---")
    print(f"Xin chào, {cau_hinh['ten_nguoi_dung']}!")
    muc_duoc_chon = MUC_HOC_TAP[:cau_hinh["so_muc_hien_thi"]]
    for so_thu_tu, muc in enumerate(muc_duoc_chon, start=1):
        dau_dong = f"{so_thu_tu}." if cau_hinh["hien_thi_so_thu_tu"] else "-"
        print(f"{dau_dong} {muc}")


def khoi_dong(duong_dan):
    cau_hinh, thong_bao = nap_cau_hinh(duong_dan)
    for dong in thong_bao:
        print(dong)
    hien_thi_ung_dung(cau_hinh)
    return cau_hinh

def main():
    cau_hinh, thong_bao = nap_cau_hinh(TEP_CAU_HINH)
    for dong in thong_bao:
        print(dong)
    hien_thi_ung_dung(cau_hinh)

    while True:
        print("\n1. Xem cấu hình hiện tại")
        print("2. Đổi tên người dùng")
        print("3. Đổi số mục hiển thị")
        print("4. Bật hoặc tắt đánh số thứ tự")
        print("0. Thoát")
        lua_chon = input("Chọn chức năng (0–4) > ").strip()

        if lua_chon == "0":
            print("Đã thoát chương trình.")
            return
        if lua_chon == "1":
            print(json.dumps(cau_hinh, ensure_ascii=False, indent=4))
            continue

        try:
            if lua_chon == "2":
                khoa = "ten_nguoi_dung"
                gia_tri = input(f"Nhập tên (1–{TEN_TOI_DA} ký tự) > ")
            elif lua_chon == "3":
                khoa = "so_muc_hien_thi"
                try:
                    gia_tri = int(input(f"Nhập số mục (1–{len(MUC_HOC_TAP)}) > "))
                except ValueError:
                    raise ValueError("Số mục phải là số nguyên") from None
            elif lua_chon == "4":
                khoa = "hien_thi_so_thu_tu"
                gia_tri = not cau_hinh[khoa]
            else:
                print("Lựa chọn không hợp lệ. Hãy chọn từ 0 đến 4.")
                continue

            cau_hinh_moi = cau_hinh.copy()
            cau_hinh_moi[khoa] = kiem_tra_gia_tri(khoa, gia_tri)
            luu_cau_hinh(cau_hinh_moi, TEP_CAU_HINH)
        except ValueError as loi:
            print(f"Không áp dụng thay đổi. {loi}.")
        except OSError as loi:
            print(f"Không lưu được cấu hình. {loi}.")
        else:
            cau_hinh = cau_hinh_moi
            print("Đã lưu cấu hình vào cau_hinh.json.")
            hien_thi_ung_dung(cau_hinh)

if __name__ == "__main__":
    main()
