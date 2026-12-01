from datetime import datetime, timedelta
from random import Random


class Xe:
    NGUONG_TOC_DO = 120
    NGUONG_NHIEN_LIEU = 15
    NGUONG_NHIET_DO = 105
    DIEM_TRU_MOI_CANH_BAO = 5

    def __init__(self):
        self.toc_do = 0
        self.nhien_lieu = 100
        self.nhiet_do = 85
        self.thoi_gian = datetime.now().replace(microsecond=0)
        self.canh_bao = []
        self.lich_su_canh_bao = []

    def cap_nhat(self, toc_do, nhien_lieu, nhiet_do):
        """Kiểm tra đầu vào trước khi lưu trạng thái mới của xe."""
        thong_so = (
            ("Tốc độ", toc_do, 0, 300, "km/h"),
            ("Nhiên liệu", nhien_lieu, 0, 100, "%"),
            ("Nhiệt độ động cơ", nhiet_do, -40, 160, "°C"),
        )
        for ten, gia_tri, nho_nhat, lon_nhat, don_vi in thong_so:
            if type(gia_tri) not in (int, float) or not nho_nhat <= gia_tri <= lon_nhat:
                raise ValueError(f"{ten} phải là số từ {nho_nhat} đến {lon_nhat} {don_vi}.")

        self.toc_do = toc_do
        self.nhien_lieu = nhien_lieu
        self.nhiet_do = nhiet_do
        self.thoi_gian += timedelta(minutes=1)

        # Kiểm tra riêng từng ngưỡng để phát hiện nhiều cảnh báo tại cùng mốc.
        self.canh_bao = []
        if self.toc_do > self.NGUONG_TOC_DO:
            self.canh_bao.append("Quá tốc độ")
        if self.nhien_lieu < self.NGUONG_NHIEN_LIEU:
            self.canh_bao.append("Sắp hết nhiên liệu")
        if self.nhiet_do > self.NGUONG_NHIET_DO:
            self.canh_bao.append("Động cơ quá nhiệt")

        if self.canh_bao:
            self.lich_su_canh_bao.append((self.thoi_gian, tuple(self.canh_bao)))

    def so_lan_canh_bao(self):
        return sum(len(canh_bao) for _, canh_bao in self.lich_su_canh_bao)

    def diem_an_toan(self):
        return max(0, 100 - self.DIEM_TRU_MOI_CANH_BAO * self.so_lan_canh_bao())

def tao_du_lieu(mssv):
    """Sinh cùng bộ thông số mỗi lần chạy với cùng MSSV."""
    rng = Random(mssv)
    return [
        (rng.randint(45, 65), rng.randint(25, 30), rng.randint(85, 92)),
        (rng.randint(70, 95), rng.randint(18, 24), rng.randint(93, 100)),
        (rng.randint(122, 140), rng.randint(15, 17), rng.randint(96, 104)),
        (rng.randint(70, 95), rng.randint(6, 10), rng.randint(108, 120)),
        # Xe đã dừng, làm mát động cơ và tiếp nhiên liệu.
        (0, rng.randint(70, 100), rng.randint(85, 95)),
    ]


def hien_thi_trang_thai(xe):
    print(f"\n{xe.thoi_gian:%d/%m/%Y %H:%M:%S}")
    print(f"Tốc độ {xe.toc_do:g} km/h | Nhiên liệu {xe.nhien_lieu:g}% | "
          f"Nhiệt độ động cơ {xe.nhiet_do:g} °C")
    if xe.canh_bao:
        for canh_bao in xe.canh_bao:
            print(f"  [!] {canh_bao}")
    else:
        print("Không có cảnh báo.")
    print(f"Điểm an toàn {xe.diem_an_toan()}/100 | Tổng cảnh báo {xe.so_lan_canh_bao()}")


def hien_thi_lich_su(xe):
    print("\nLỊCH SỬ CẢNH BÁO TRONG PHIÊN")
    if not xe.lich_su_canh_bao:
        print("Chưa có cảnh báo.")
        return

    for thoi_gian, danh_sach in xe.lich_su_canh_bao:
        print(f"{thoi_gian:%d/%m/%Y %H:%M:%S} | {', '.join(danh_sach)}")
    print(f"Tổng số lần cảnh báo {xe.so_lan_canh_bao()} | Điểm an toàn {xe.diem_an_toan()}/100")


def nhap_so(loi_nhac):
    try:
        return float(input(loi_nhac).strip().replace(",", "."))
    except ValueError:
        raise ValueError("Vui lòng nhập một số hợp lệ.") from None

def main():
    print("MÔ PHỎNG BẢNG ĐIỀU KHIỂN XE")
    mssv = input("Nhập mã số sinh viên (MSSV): ").strip()
    while not mssv:
        print("MSSV không được để trống.")
        mssv = input("Nhập mã số sinh viên (MSSV): ").strip()

    xe = Xe()
    print(f"\nCảnh báo khi tốc độ > {Xe.NGUONG_TOC_DO} km/h, "
          f"nhiên liệu < {Xe.NGUONG_NHIEN_LIEU}%, "
          f"nhiệt độ động cơ > {Xe.NGUONG_NHIET_DO} °C.")
    print("Mỗi lần cập nhật hợp lệ tăng thời gian mô phỏng thêm một phút.")
    print(f"Mỗi cảnh báo tại một mốc trừ {Xe.DIEM_TRU_MOI_CANH_BAO} điểm từ 100 điểm ban đầu.")

    while True:
        print("\n1. Chạy mô phỏng theo MSSV")
        print("2. Nhập thông số thủ công")
        print("3. Xem trạng thái và điểm an toàn")
        print("4. Xem lịch sử cảnh báo")
        print("0. Thoát")
        lua_chon = input("Chọn chức năng: ").strip()

        if lua_chon == "1":
            for buoc, thong_so in enumerate(tao_du_lieu(mssv), start=1):
                xe.cap_nhat(*thong_so)
                print(f"\n--- Mốc mô phỏng {buoc} ---")
                hien_thi_trang_thai(xe)
        elif lua_chon == "2":
            try:
                toc_do = nhap_so("Tốc độ (km/h): ")
                nhien_lieu = nhap_so("Nhiên liệu (%): ")
                nhiet_do = nhap_so("Nhiệt độ động cơ (°C): ")
                xe.cap_nhat(toc_do, nhien_lieu, nhiet_do)
            except ValueError as loi:
                print(f"Dữ liệu không hợp lệ. {loi}")
            else:
                hien_thi_trang_thai(xe)
        elif lua_chon == "3":
            hien_thi_trang_thai(xe)
        elif lua_chon == "4":
            hien_thi_lich_su(xe)
        elif lua_chon == "0":
            print("Đã kết thúc mô phỏng.")
            return
        else:
            print("Vui lòng chọn chức năng từ 0 đến 4.")

if __name__ == "__main__":
    main()
