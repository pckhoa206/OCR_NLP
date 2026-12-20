# Phân Công Khối Lượng 4 Thành Viên (Nhóm CV04)

Toàn bộ **1.599 trang phân công** (cộng trang tiêu đề pilot `PDF 7` của `VPO_01` = **1.600 trang OCR**) được ghi theo 4 thành viên trong [`config/member_splits.json`](../config/member_splits.json), sau khi bổ sung Batch A (`VPO_03` PDF `688–703`) và cân bằng lại ranh giới `VPO_03` để cả 4 thành viên đều đạt `>= 2.000` cặp hợp lệ duy nhất:

| Thành viên | Nhánh / Mã | `CV04_VPO_01` (`374+1` tr) | `CV04_VPO_02` (`414` tr) | `CV04_VPO_03` (`811` tr) | Tổng trang OCR | Cặp hợp lệ (`Đạt >= 2.000`) |
| :--- | :---: | :--- | :--- | :--- | :-: | :-: |
| **Phạm Chấn Khoa** | `khoa` | `94` tr + `1` pilot (`PDF 8–101, 7`) | `104` tr (`PDF 134–237`) | `135` tr (`PDF 17–152`) | `333` (`+1`) | **`2.235`** (`+235`) |
| **Trần Trung Hiếu** | `hieu` | `94` tr (`PDF 102–195`) | `104` tr (`PDF 238–341`) | `170` tr (`PDF 153–322`) | `368` | **`2.166`** (`+166`) |
| **Lê Gia Khánh** | `khanh` | `94` tr (`PDF 196–289`) | `103` tr (`PDF 342–444`) | `292` tr (`PDF 323–647`) | `489` | **`2.250`** (`+250`) |
| **Cái Hoàng Bảo Kin** | `kin` | `92` tr (`PDF 290–381`) | `103` tr (`PDF 445–547`) | `214` tr (`PDF 648–861`) | `409` | **`2.190`** (`+190`) |
| **Tổng nhóm CV04** | | **375 trang** | **414 trang** | **811 trang** | **1.600 trang** | **`8.841` cặp hợp lệ (`4/4 Đạt`)** |

Truy vết từng dòng được lưu tại `CV04_VPO_0x/04_dong_hang/VPO_0x_provenance.tsv`. Toàn bộ tập dữ liệu sau vòng 3 đạt **9.488 dòng** (gồm **533 dòng tiêu đề** và **8.955 dòng nội dung**, tương ứng **8.841 cặp hợp lệ duy nhất** khi loại trùng lặp trong phạm vi từng thành viên). Chi tiết thống kê từng cuốn và từng thành viên xem tại [SAN_LUONG_THANH_VIEN.xlsx](SAN_LUONG_THANH_VIEN.xlsx) và [CHANGELOG_STT.xlsx](CHANGELOG_STT.xlsx).

## Quy Chuẩn Áp Dụng (Theo Góp Ý Chị Lưu Như)
- **Dòng tiêu đề riêng**: Mỗi bài thơ/văn/tiểu phẩm có 1 dòng tiêu đề riêng trước nội dung chính, đặt đúng 4 cột.
- **4 cột đồng nhất (`Hán` – `Dịch âm` – `Dịch nghĩa` – `Dịch thơ`)**: Cột không có trong nguyên bản để trống `""` (bài cuối `VPO_01` để trống `Dịch nghĩa`; văn xuôi `VPO_03` để trống `Dịch thơ`; `VPO_02` đưa *Dịch theo nguyên điệu* vào `Dịch thơ`).
