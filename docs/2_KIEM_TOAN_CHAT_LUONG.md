# Kiểm Toán Chất Lượng Và Quét Lệch Hàng Toàn Cục (Nhóm CV04 — Sau đợt đối chiếu cuối)

Tài liệu tổng hợp kết quả kiểm định tự động (`main.py validate`, `tools/detect_drift.py`) trên toàn bộ **9.488 dòng** và kết quả kiểm toán mẫu độc lập đối chiếu trực tiếp ảnh scan gốc sau 4 vòng hiệu đính.

---

## 1. Kiểm Định Cấu Trúc, Cờ QA Và Quét Lệch Hàng Toàn Cục (`detect_drift.py`)

| Cuốn | Tổng dòng | Tiêu đề | Dòng nội dung | Cờ QA tự động (toàn bảng) | Cờ lệch Hán–Âm | Cụm lệch ≥3 | Dồn đoạn (Type C) | Lọt tiểu sử/chú thích (Type B) | Hán ≤2 chữ* | Lỗi ranh trang `VPO_02` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `VPO_01` | 1.177 | 25 | 1.152 | 23 (1,95%) | 0 | 0 | 0 | 0 | 0 | 0 |
| `VPO_02` | 2.254 | 179 | 2.075 | 7 (0,31%) | 0 | 0 | 0 | 0 | 1 | 0 |
| `VPO_03` | 6.057 | 329 | 5.728 | 29 (0,48%) | 0 | 0 | 0 | 0 | 1 | 0 |
| **Tổng** | **9.488** | **533** | **8.955** | **59 (0,62%)** | **0** | **0** | **0** | **0** | **2** | **0** |

- **Cờ QA riêng thân bài (loại trừ dòng tiêu đề)**: `54 / 8.955` (`0,60%`), gồm `VPO_01`: `22/1.152` (`1,91%`), `VPO_02`: `6/2.075` (`0,29%`), `VPO_03`: `26/5.728` (`0,45%`).
- **Đồng nhất tệp bàn giao**: 3/3 bộ sách đạt `is_valid = true`, `TSV == XLSX` 100%, 4 tệp `03_text_sach/{han,dich_am,dich_nghia,dich_tho}.txt` chuẩn UTF-8 NFC khớp 100% từng ký tự với TSV; `0` lỗi thiếu vế, `0` lỗi định dạng, `0` sót nhãn chú thích; **20/20** ca kiểm thử `unittest` đạt 100%.
- *Ghi chú cột `Hán ≤2 chữ` & `Cờ lệch Hán–Âm`*: Cả 2 dòng `Hán ≤2 chữ` đều là câu nguyên bản thật sự có đúng 2 chữ Hán trong sách in (`VPO_02 L1870` `識得，` / *Thức đắc;* và `VPO_03 L4720` `拈香。` / *Niêm hương:*), không có dòng Hán vỡ/rớt chữ. Cả 3 sách đạt **`0` cờ lệch Hán–Âm**.

---

## 2. Kiểm Toán Mẫu Ngẫu Nhiên Đối Chiếu Trực Tiếp Ảnh Scan (Vòng 4)

- **Phạm vi hiệu đính Vòng 4 (`config/ocr_corrections.json`)**: Áp dụng tự động **`12.068` bản sửa** trên `11.043` ô khác nhau, đối chiếu ảnh scan gốc (`VPO_01`: `2.102`, `VPO_02`: `1.547`, `VPO_03`: `8.419`) qua `apply_cell_corrections` trong `src/corpus_pipeline.py` (sửa lỗi chữ Hán nhầm nét, giản thể → phồn thể, dấu thanh/âm tiết dịch âm, chính tả cột Dịch nghĩa và Dịch thơ, dòng dịch đầu trang bị rớt ở `VPO_02`, tiêu đề lệch và số chú thích thừa; giữ nguyên lỗi in gốc và dị thể của sách).
- **Ước lượng tỷ lệ lỗi thực tế bằng mẫu ngẫu nhiên soi trực tiếp ảnh scan**:

| Thời điểm kiểm toán | Số dòng lỗi / Mẫu soi ảnh | Tỷ lệ lỗi ước tính | Khoảng tin cậy 95% (Wilson) |
| :--- | :---: | :---: | :---: |
| Đầu Vòng 4 (chỉ soi Hán và Dịch âm) | `50 / 600` dòng | `8,3%` | `6,4% – 10,8%` |
| Giữa Vòng 4 (chỉ soi Hán và Dịch âm) | `18 / 300` dòng | `6,0%` | `3,8% – 9,3%` |
| **Cuối Vòng 4 (soi cả 4 cột, hạt giống `20261226`)** | **`13 / 150` dòng** | **`8,7%`** | **`5,1% – 14,3%`** |

- **Cách đếm mẫu cuối**: `13` dòng sai nội dung (chữ Hán, âm đọc, từ dịch hoặc ranh câu). Tính thêm `5` dòng chỉ sai dấu câu, ngoặc hoặc chính tả nhỏ thì là `18/150` (`12,0%`, CI `7,7% – 18,2%`).
- **Kết luận**: Cận trên của khoảng tin cậy nằm dưới mục tiêu nội bộ `≤ 20%` và ngưỡng nghiệm thu `≤ 30%`. Các lỗi tìm thấy và lỗi cùng dạng trên cả 3 sách đã được sửa **sau khi đo** (`113` ô); chưa lấy mẫu mới sau lần sửa này nên không suy ra con số thấp hơn. Hai mẫu `600` và `300` dòng chỉ soi cột Hán và Dịch âm, không đại diện cho hai cột dịch.
- **Phần còn thiếu đã biết ở `VPO_03`**: (1) trang PDF 25 scan trắng nên `61` dòng `L89–L149` trống Dịch âm; Dịch nghĩa `L12–L23` cũng lấy từ bản bổ sung của nhóm, không đối chiếu được với ảnh. (2) Ít nhất `11` tác phẩm ngắn có trong bản in nhưng chưa có trong bảng: *Mai* (số 182), *Thiên Trường phủ*, *Quân tu ký*, *Trúc nô minh*, *Nguyệt trung quế*, *Vãn Tư đồ Văn Huệ Vương*, *Chu trung tức sự*, *Cúc*, *Nghệ-an hành điện*, *Cử thiện ác nhân vật…*, *Tặng Trần Quang Khải*.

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
- \*\* Cả 4 ca lỗi thực chất ghi nhận cuối Vòng 3 (`VPO_02 L1069`; `VPO_03 L4356, L4378, L5603`) đều đã được đối chiếu ảnh scan gốc và khắc phục dứt điểm trong bản cập nhật cuối (`config/polish_review.json`: `203` cụm) trước khi bước sang hiệu đính OCR Vòng 4 (`12.068` bản sửa).

## Kiểm tra hồi quy theo dòng

Đối chiếu bốn trường của 4.040 dòng đã khớp với bản `6414997` sau khi ánh xạ lại các vị trí tách và gộp. Có 4.039 dòng giữ nguyên từng ký tự. Riêng VPO_03 dòng 5962 đổi 空水 thành 空翠 và Không thủy thành Không thúy, giữ nguyên hai lớp dịch. Không có thay đổi ngoài 270 dòng nguồn trong phạm vi rà soát. Cả 12.068 thao tác sửa ô đều áp dụng được. Các mẫu ngẫu nhiên ở trên phản ánh thời điểm lấy mẫu trước đợt đối chiếu cuối.
