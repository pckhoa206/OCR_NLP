# Kiểm Toán Chất Lượng Và Quét Lệch Hàng Toàn Cục (Nhóm CV04 — Sau Vòng 4)

Tài liệu tổng hợp kết quả kiểm định tự động (`main.py validate`, `tools/detect_drift.py`) trên toàn bộ **9.488 dòng** và kết quả kiểm toán mẫu độc lập đối chiếu trực tiếp ảnh scan gốc sau 4 vòng hiệu đính.

---

## 1. Kiểm Định Cấu Trúc, Cờ QA Và Quét Lệch Hàng Toàn Cục (`detect_drift.py`)

| Cuốn | Tổng dòng | Tiêu đề | Dòng nội dung | Cờ QA tự động (toàn bảng) | Cờ lệch Hán–Âm | Cụm lệch ≥3 | Dồn đoạn (Type C) | Lọt tiểu sử/chú thích (Type B) | Hán ≤2 chữ* | Lỗi ranh trang `VPO_02` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `VPO_01` | 1.177 | 25 | 1.152 | 23 (1,95%) | 0 | 0 | 0 | 0 | 0 | 0 |
| `VPO_02` | 2.254 | 179 | 2.075 | 29 (1,29%) | 22 | 0 | 0 | 0 | 1 | 0 |
| `VPO_03` | 6.057 | 329 | 5.728 | 37 (0,61%) | 0 | 0 | 0 | 0 | 1 | 0 |
| **Tổng** | **9.488** | **533** | **8.955** | **89 (0,94%)** | **22** | **0** | **0** | **0** | **2** | **0** |

- **Cờ QA riêng thân bài (loại trừ dòng tiêu đề)**: `77 / 8.955` (`0,86%`), gồm `VPO_01`: `22/1.152` (`1,91%`), `VPO_02`: `21/2.075` (`1,01%`), `VPO_03`: `34/5.728` (`0,59%`).
- **Đồng nhất tệp bàn giao**: 3/3 bộ sách đạt `is_valid = true`, `TSV == XLSX` 100%, 4 tệp `03_text_sach/{han,dich_am,dich_nghia,dich_tho}.txt` chuẩn UTF-8 NFC khớp 100% từng ký tự với TSV; `0` lỗi thiếu vế, `0` lỗi định dạng, `0` sót nhãn chú thích; **20/20** ca kiểm thử `unittest` đạt 100%.
- *Ghi chú cột `Hán ≤2 chữ` & `Cờ lệch Hán–Âm`*: Cả 2 dòng `Hán ≤2 chữ` đều là câu nguyên bản thật sự có đúng 2 chữ Hán trong sách in (`VPO_02 L1870` `識得，` / *Thức đắc;* và `VPO_03 L4720` `拈香。` / *Niêm hương:*), không có dòng Hán vỡ/rớt chữ. Cả `VPO_01` và `VPO_03` đạt **`0` cờ lệch Hán–Âm**; toàn bộ 22 cờ còn lại ở `VPO_02` đều là tiền tố tên điệu từ trong ngoặc ở đầu cột Dịch âm (như `(Lãng đào sa)`).

---

## 2. Kiểm Toán Mẫu Ngẫu Nhiên Đối Chiếu Trực Tiếp Ảnh Scan (Vòng 4)

- **Phạm vi hiệu đính Vòng 4 (`config/ocr_corrections.json`)**: Áp dụng tự động **`4.716` ô hiệu đính OCR** đối chiếu trực tiếp ảnh scan gốc (`VPO_01`: `772`, `VPO_02`: `391`, `VPO_03`: `3.553`) qua `apply_cell_corrections` trong `src/corpus_pipeline.py` (sửa lỗi chữ Hán nhầm nét, giản thể → phồn thể, dấu thanh/âm tiết dịch âm, tiêu đề lệch và xóa số chú thích thừa; giữ nguyên lỗi in gốc và dị thể của sách).
- **Ước lượng tỷ lệ lỗi thực tế bằng mẫu ngẫu nhiên soi trực tiếp ảnh scan**:

| Thời điểm kiểm toán | Số dòng lỗi / Mẫu soi ảnh | Tỷ lệ lỗi ước tính | Khoảng tin cậy 95% (Wilson) |
| :--- | :---: | :---: | :---: |
| Đầu đợt Vòng 4 (trước khi sửa OCR) | `50 / 600` dòng | `8,3%` | `6,4% – 10,8%` |
| **Sau Vòng 4 (mẫu ngẫu nhiên mới)** | **`18 / 300` dòng** | **`6,0%`** | **`3,8% – 9,3%`** |

- **Kết luận**: Với độ tin cậy `95%`, tỷ lệ lỗi thực tế toàn cục hiện **dưới `10%`** (vượt xa ngưỡng nghiệm thu `≤ 30%` và mục tiêu nội bộ `≤ 20%`). Toàn bộ `18` ca lỗi phát hiện trong mẫu mới cũng đã được sửa bổ sung; phần lỗi còn tồn đọng chủ yếu là sai dấu thanh nhỏ ở cột `Dịch âm` của `VPO_03`.

---

## 3. Kiểm Toán Mẫu Phân Tầng 400 Dòng Theo Thành Viên (Sau Vòng 3 — Hạt Giống `20261215`)

- **Thiết kế mẫu**: `400` dòng nội dung (`is_title == 0`), lấy **`100` dòng / thành viên**, phân tầng tỷ lệ theo 3 bộ sách (`VPO_01`: `53`, `VPO_02`: `92`, `VPO_03`: `255`).

| Thành viên | Phân tầng `VPO_01 / 02 / 03` | Tổng mẫu | Sạch (0 cờ) | Cờ giả | Khuyết PDF 25* | Nhiễu OCR (khớp câu) | Lỗi thực chất** |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Trần Trung Hiếu (`hieu`) | `14 / 25 / 61` | 100 | 85 | 5 | 0 | 9 | 1 |
| Lê Gia Khánh (`khanh`) | `13 / 22 / 65` | 100 | 90 | 3 | 0 | 5 | 2 |
| Phạm Chấn Khoa (`khoa`) | `11 / 21 / 68` | 100 | 85 | 4 | 4 | 7 | 0 |
| Cái Hoàng Bảo Kin (`kin`) | `15 / 24 / 61` | 100 | 85 | 5 | 0 | 9 | 1 |
| **Tổng (tỷ lệ / 400)** | **`53 / 92 / 255`** | **400** | **345 (86,25%)** | **17 (4,25%)** | **4 (1,00%)** | **30 (7,50%)** | **4 (1,00%)** |

- \* 4 dòng thuộc *Thiền tông chỉ nam tự* (`VPO_03 PDF 25` bị trắng trong bản in gốc nên giữ trống `Dịch âm`).
- \*\* Cả 4 ca lỗi thực chất ghi nhận cuối Vòng 3 (`VPO_02 L1069`; `VPO_03 L4356, L4378, L5603`) đều đã được đối chiếu ảnh scan gốc và khắc phục dứt điểm trong bản cập nhật cuối (`config/polish_review.json`: `196` cụm) trước khi bước sang hiệu đính OCR Vòng 4 (`4.716` ô).
