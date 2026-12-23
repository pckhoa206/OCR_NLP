# Kiểm Toán Chất Lượng Và Quét Lệch Hàng Toàn Cục (Nhóm CV04 — Sau đợt đối chiếu cuối)

Tài liệu tổng hợp kết quả kiểm định tự động (`main.py validate`, `tools/detect_drift.py`) trên toàn bộ **9.557 dòng** và kết quả kiểm toán mẫu độc lập đối chiếu trực tiếp ảnh scan gốc sau 4 vòng hiệu đính.

---

## 1. Kiểm Định Cấu Trúc, Cờ QA Và Quét Lệch Hàng Toàn Cục (`detect_drift.py`)

| Cuốn | Tổng dòng | Tiêu đề | Dòng nội dung | Cờ QA tự động (toàn bảng) | Cờ lệch Hán–Âm | Cụm lệch ≥3 | Dồn đoạn (Type C) | Lọt tiểu sử/chú thích (Type B) | Hán ≤2 chữ* | Lỗi ranh trang `VPO_02` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `VPO_01` | 1.177 | 25 | 1.152 | 22 (1,87%) | 0 | 0 | 0 | 0 | 0 | 0 |
| `VPO_02` | 2.254 | 179 | 2.075 | 4 (0,18%) | 0 | 0 | 0 | 0 | 1 | 0 |
| `VPO_03` | 6.126 | 340 | 5.786 | 28 (0,46%) | 0 | 0 | 0 | 0 | 1 | 0 |
| **Tổng** | **9.557** | **544** | **9.013** | **54 (0,57%)** | **0** | **0** | **0** | **0** | **2** | **0** |

- **Cờ QA riêng thân bài (loại trừ dòng tiêu đề)**: `50 / 9.013` (`0,55%`), gồm `VPO_01`: `21/1.152` (`1,82%`), `VPO_02`: `4/2.075` (`0,19%`), `VPO_03`: `25/5.786` (`0,43%`).
- **Đồng nhất tệp bàn giao**: 3/3 bộ sách đạt `is_valid = true`, `TSV == XLSX` 100%, 4 tệp `03_text_sach/{han,dich_am,dich_nghia,dich_tho}.txt` chuẩn UTF-8 NFC khớp 100% từng ký tự với TSV; `0` lỗi thiếu vế, `0` lỗi định dạng, `0` sót nhãn chú thích; **20/20** ca kiểm thử `unittest` đạt 100%.
- *Ghi chú cột `Hán ≤2 chữ` & `Cờ lệch Hán–Âm`*: Cả 2 dòng `Hán ≤2 chữ` đều là câu nguyên bản thật sự có đúng 2 chữ Hán trong sách in (`VPO_02 L1870` `識得，` / *Thức đắc;* và `VPO_03 L4720` `拈香。` / *Niêm hương:*), không có dòng Hán vỡ/rớt chữ. Cả 3 sách đạt **`0` cờ lệch Hán–Âm**.

---

## 2. Kiểm Toán Mẫu Ngẫu Nhiên Đối Chiếu Trực Tiếp Ảnh Scan (Vòng 4)

- **Phạm vi hiệu đính Vòng 4 (`config/ocr_corrections.json`)**: Áp dụng tự động **`12.199` bản sửa** trên `11.093` ô khác nhau, đối chiếu ảnh scan gốc (`VPO_01`: `2.166`, `VPO_02`: `1.556`, `VPO_03`: `8.477`) qua `apply_cell_corrections` trong `src/corpus_pipeline.py` (sửa lỗi chữ Hán nhầm nét, giản thể → phồn thể, dấu thanh/âm tiết dịch âm, chính tả cột Dịch nghĩa và Dịch thơ, dòng dịch đầu trang bị rớt ở `VPO_02`, tiêu đề lệch và số chú thích thừa; giữ nguyên lỗi in gốc và dị thể của sách).
- **Ước lượng tỷ lệ lỗi thực tế bằng mẫu ngẫu nhiên soi trực tiếp ảnh scan**:

| Thời điểm kiểm toán | Số dòng lỗi / Mẫu soi ảnh | Tỷ lệ lỗi ước tính | Khoảng tin cậy 95% (Wilson) |
| :--- | :---: | :---: | :---: |
| Đầu Vòng 4 (chỉ soi Hán và Dịch âm) | `50 / 600` dòng | `8,3%` | `6,4% – 10,8%` |
| Giữa Vòng 4 (chỉ soi Hán và Dịch âm) | `18 / 300` dòng | `6,0%` | `3,8% – 9,3%` |
| **Cuối Vòng 4 (soi cả 4 cột, hạt giống `20261226`)** | **`13 / 150` dòng** | **`8,7%`** | **`5,1% – 14,3%`** |

- **Cách đếm mẫu cuối**: `13` dòng sai nội dung (chữ Hán, âm đọc, từ dịch hoặc ranh câu). Tính thêm `5` dòng chỉ sai dấu câu, ngoặc hoặc chính tả nhỏ thì là `18/150` (`12,0%`, CI `7,7% – 18,2%`).
- **Kết luận**: Cận trên của khoảng tin cậy nằm dưới mục tiêu nội bộ `≤ 20%` và ngưỡng nghiệm thu `≤ 30%`. Các lỗi tìm thấy và lỗi cùng dạng trên cả 3 sách đã được sửa **sau khi đo** (`113` ô); chưa lấy mẫu mới sau lần sửa này nên không suy ra con số thấp hơn. Hai mẫu `600` và `300` dòng chỉ soi cột Hán và Dịch âm, không đại diện cho hai cột dịch.
- **Nguồn bổ sung của VPO_03.** Đã khôi phục cả 11 bài từng ghi nhận thiếu. [Bảng kiểm kê](1_KIEM_KE_NGUON_VA_PHAN_CONG.md) ghi rõ trang và dải dòng. PDF 25 trong tệp gốc trắng nên 61 dòng L89–149 vẫn trống Dịch âm. Dịch nghĩa L12–23 theo bản bổ sung của nhóm, chưa thể so với ảnh trang đó.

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
- \*\* Cả 4 ca lỗi thực chất ghi nhận cuối Vòng 3 (`VPO_02 L1069`; `VPO_03 L4356, L4378, L5603`) đều đã được đối chiếu ảnh scan gốc và khắc phục dứt điểm trong bản cập nhật cuối (`config/polish_review.json`: `211` cụm) trước khi bước sang hiệu đính OCR Vòng 4 (`12.199` bản sửa).

## Kiểm tra hồi quy theo dòng

- Từ `6414997` đến `7ad7d88`, sau khi ánh xạ các dòng tách và gộp, 4.039 dòng đã xác nhận giữ nguyên cả bốn trường. Riêng VPO_03 dòng 5962 đổi 空水 thành 空翠 và Không thủy thành Không thúy, giữ nguyên hai lớp dịch.
- Từ `7ad7d88` đến `4c95cf1`, cả 4.040 dòng trên và 140 dải đối chiếu giữ nguyên. So với 9.488 dòng trước khi bổ sung, chỉ tám ô thuộc sáu dòng thay đổi. VPO_02 có hai ô dịch nghĩa và hai ô lặp thừa. VPO_03 có một ô dịch âm và ba ô dịch nghĩa của lạc khoản. Không dời dòng cũ.
- Kiểm tra riêng 69 dòng mới với chỉ số tiêu đề, trang nguồn và bốn lớp văn bản. Không có cặp mới trùng dữ liệu cũ. Cả 12.199 thao tác sửa ô áp dụng được. Mẫu kiểm toán ngẫu nhiên ở trên phản ánh thời điểm trước đợt bổ sung.
- Các cờ còn lại cần đọc theo ngữ cảnh. Ví dụ, hai câu Hán ở VPO_01 dòng 498 có chung một câu thơ Việt trên PDF 179. VPO_02 dòng 2115 có âm của cả hai vế nhưng PDF 529 chỉ in nghĩa của vế chúc tụng. Nhóm giữ theo bản in.
- Từ `4c95cf1` đến `62e112b`, nhóm sửa 17 ô trên 17 dòng theo ảnh gốc (11 ở VPO_01, 1 ở VPO_02 và 5 ở VPO_03). Cả 4.040 dòng được bảo vệ vẫn khớp từng ô. Số dòng, thứ tự và trang nguồn giữ nguyên.
- Từ `62e112b` đến `c6c71e9`, đã đối chiếu và sửa 73 ô trên 48 dòng, giữ nguyên 4.040 dòng đã khóa cả về nội dung và truy vết. Tổng số cờ giảm từ 56 xuống 55 nhờ khôi phục đúng nhan đề dịch nghĩa VPO_02 dòng 647. Số cờ thân bài giữ nguyên. Các cờ tự động không đo trực tiếp tỷ lệ lỗi nội dung.
- Đã sửa liên kết trang cho 156 dòng. Ngoài các trang đã đối chiếu, số trang do thuật toán suy ra có thể sai khi câu ngắn hoặc lặp ở nhiều tác phẩm. Các khác biệt ở VPO_02 dòng 658 và 1870 được ghi riêng trong [Ghi chú bản in](GHI_CHU_BAN_IN.xlsx).

## Kiểm tra hồi quy ngày 23/12

Danh sách xác nhận gồm 300, 978 và 2.816 dòng theo số thứ tự của bản rà. Khi đối chiếu với c6c71e9, 4.094 vị trí này ứng với 4.092 dòng hiện hữu vì bốn dòng 761–764 của VPO_03 đã được ghép thành hai ở đợt trước. Không thay ranh các dòng này. Trong 4.094 vị trí, 4.079 giữ nguyên bốn cột. 15 vị trí được sửa đúng một ô theo ảnh. Bảng sau ghi năm vị trí của đợt đầu, 10 vị trí còn lại ở mục kế tiếp.

| VPO_03 bản rà | Dòng nộp | PDF | Hiệu đính |
| --- | --- | --- | --- |
| 216 | 220 | 30 | 不恪 thành 不恡 theo âm bất lận |
| 584 | 587 | 70 | 紙 thành 祇 ở vế hướng thượng nhất lộ |
| 885 | 885 | 93 | Bô bãn thành Bô hãn |
| 1514 | 1514 | 155 | Khôi phục “tâm thân” trong bản dịch nghĩa |
| 2158 | 2158 | 206 | Khôi phục “bất kinh thần nộ.” |

Hai dòng 1542 và 5517 từng thuộc danh sách 4.040, nay chuyển sang diện cần dóng. Dòng 1543 của VPO_03, 2199 của VPO_02 và 599 của VPO_01 được đối chiếu riêng theo từng cuốn. Kiểm tra tự động so sánh cả nội dung, trang nguồn và vị trí sau khi gộp, tách. Cờ QA giảm từ 55 xuống 54 trên toàn bảng và từ 51 xuống 50 ở thân bài. Chưa đo lại tỷ lệ lỗi thực bằng mẫu độc lập.

## Quét cặp chữ và âm

Công cụ `tools/check_readings.py` thống kê âm thường gặp của từng chữ trong ngữ liệu và liệt kê các cặp hiếm. Cờ lệch Hán–Âm bằng 0 không loại trừ nhóm lỗi này vì kiểm tra cũ cho phép một tỷ lệ lệch trong mỗi câu. Nhóm đã soi các cặp đáng ngờ trên ảnh và sửa 22 ô.

| Sách | Dòng nộp | Hiệu đính theo ảnh |
| --- | --- | --- |
| VPO_01 | 308 | 鄭 thành 鄴, âm Nghiệp |
| VPO_01 | 652 | bà tửu thành bả tửu |
| VPO_01 | 697, 751, 752, 754, 756, 758, 771, 785, 788 | thinh thành thính, chữ 聽 |
| VPO_01 | 1014 | phất phát thành phất phất |
| VPO_02 | 7 | tình lang thành tinh lang, chữ 星 |
| VPO_02 | 2122 | 悵 thành 棖, âm trành |
| VPO_03 | 187 | 偏計 thành 徧計, âm biến kế |
| VPO_03 | 1322 | 主人公 thành 主人翁 |
| VPO_03 | 1747 | Khôi phục 深 trong 當生深信 |
| VPO_03 | 1852, 2253 | vòng tri thành võng tri |
| VPO_03 | 2216 | châu manh thành châu hoăng |
| VPO_03 | 3674 | 報 thành 扱, âm tháp |
| VPO_03 | 5413 | tầng điên thành tằng điên |

Không dời dòng nào. Mười ô thuộc các dòng đã xác nhận, mỗi ô được khai báo riêng trong `tools/audit_revision.py`. Sửa “võng tri” làm hai dòng trùng nhau, nên số cặp hợp lệ giảm từ 8.842 xuống 8.841.

Nhiều cặp lệch là do sách in, ví dụ 石鄉 đọc Thạch Khanh hoặc 是極三途 đọc thị chửng tam đồ. Nhóm giữ nguyên. Chữ cuối câu 玉琮珠 ở VPO_03 dòng 3162 chưa đọc chắc, vì ảnh in chữ có bộ ngọc với âm vinh.

## Đối chiếu ba đoạn sám hối trong VPO_03

Ba đoạn có chung câu 罔知正道. Nhóm đối chiếu theo tên bài và sửa 14 chỉ dẫn trang. Chữ Hán và phiên âm ở trang đầu mỗi cặp, dịch nghĩa ở trang kế tiếp.

| Trang PDF | Dòng TSV | Dấu câu đã khôi phục trong cột Dịch âm |
|---|---|---|
| 185–186 | 1850–1853 | 1851 dùng dấu chấm phẩy sau “bản tâm” |
| 196–197 | 1981–1986 | 1983 dùng dấu phẩy sau “kiếp lai”, 1986 dùng dấu hai chấm sau “khổ” |
| 215–216 | 2249–2254 | 2253 dùng dấu chấm sau “đạo”, 2254 dùng dấu chấm phẩy sau “khổ” |

So với 9eb323d, cả bốn cột của các dòng đã xác nhận đều giữ nguyên. Ở dòng 1984, bản in ngắt sau “bản tâm” bằng dấu chấm phẩy, ô đã xác nhận giữ dấu hai chấm. Sau khi đối chiếu dấu câu, dòng 1986 trùng 2122 và dòng 2254 trùng 1853 thay cho cặp trùng 1986 và 2254 trước đó. Tổng số cặp hợp lệ giảm từ 8.841 xuống 8.840.
