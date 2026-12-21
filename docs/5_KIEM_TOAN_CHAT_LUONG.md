# Kiểm Toán Chất Lượng Ngữ Liệu Song Song Hán–Việt (Sau Vòng 4 — CV04)

## 0. Kết quả kiểm toán mẫu ngẫu nhiên đối chiếu trực tiếp ảnh scan (Vòng 4 — `config/ocr_corrections.json`)

- **Phạm vi hiệu đính Vòng 4**: Bổ sung **`4.650` ô hiệu đính OCR** đối chiếu trực tiếp ảnh scan gốc (`VPO_01`: `768` ô, `VPO_02`: `367` ô, `VPO_03`: `3.515` ô) trong `config/ocr_corrections.json`, áp dụng tự động qua `apply_cell_corrections` trong `src/corpus_pipeline.py`.
- **Nội dung sửa**: Sửa lỗi nhận dạng chữ Hán, chuẩn hóa giản thể → phồn thể đúng bản in, sửa lỗi dấu thanh/âm tiết ở cột `Dịch âm`, khắc phục tiêu đề/rớt chữ và loại bỏ số chú thích thừa; giữ nguyên lỗi in gốc và dị thể của sách.
- **Đánh giá hiệu quả bằng soi mẫu ngẫu nhiên đối chiếu ảnh scan**:

| Thời điểm kiểm toán | Số dòng lỗi / Mẫu soi ảnh | Tỷ lệ lỗi ước tính | Khoảng tin cậy 95% (Wilson) |
| :--- | :---: | :---: | :---: |
| Đầu đợt Vòng 4 (trước khi sửa OCR) | `50 / 600` dòng | `8,3%` | `6,4% – 10,8%` |
| **Sau Vòng 4 (mẫu ngẫu nhiên mới)** | **`18 / 300` dòng** | **`6,0%`** | **`3,8% – 9,3%`** |

- **Kết luận Vòng 4**: Với độ tin cậy `95%`, tỷ lệ lỗi OCR thực tế toàn cục hiện **dưới `10%`** (vượt xa ngưỡng nghiệm thu `≤ 30%` và mục tiêu nội bộ `≤ 20%`). Toàn bộ `18` ca lỗi phát hiện trong mẫu mới cũng đã được sửa bổ sung; phần lỗi còn tồn đọng chủ yếu là sai dấu thanh nhỏ ở cột `Dịch âm` của `VPO_03`. Cờ QA tự động toàn cục giảm còn **`96 / 9.488` (`1,01%`)**, cờ lệch Hán–âm giảm từ `145` xuống **`40`**, và `detect_drift.py` giữ vững **`0 / 0 / 0 / 0`**.

---

## Lịch sử đối chiếu: Kiểm Toán Mẫu Phân Tầng 400 Dòng (Sau Vòng 3)

- **Phương pháp**: **Kiểm toán bán tự động có AI hỗ trợ (Automated + AI-assisted sample audit)** trên bộ dữ liệu Vòng 3 hoàn chỉnh (`config/polish_review.json` gồm `179` cụm); yêu cầu **4 thành viên đối soát chéo xác nhận thủ công** ở mục 3 trước khi nộp bản cuối cùng.
- **Hạt giống lấy mẫu cố định**: `random.Random(20261215)` (cùng thiết kế và bộ quy tắc rà tự động với Vòng 2 để so sánh trực tiếp trước/sau Vòng 3).
- **Thiết kế mẫu**: `400` dòng nội dung (`is_title == 0`), lấy **`100` dòng / thành viên**, phân tầng tỷ lệ theo số dòng của từng thành viên trên `VPO_01`, `VPO_02` và `VPO_03` (`CV04_VPO_0x/04_dong_hang/VPO_0x_parallel.tsv` + `VPO_0x_provenance.tsv`).
- **Tiêu chí rà tự động trên mỗi dòng mẫu**: (1) kiểm tra cột bắt buộc rỗng (`Hán`, `Dịch âm`, `Dịch nghĩa/Dịch thơ`), (2) khớp độ dài & từ điển âm Hán–Việt (`verify_han_phien_am_pair`, cờ khi lệch số âm tiết hoặc `confidence < 0.25`), (3) phát hiện rò rỉ tiểu sử/chú thích Type B (`_LEAKAGE_RE`), (4) tỷ lệ từ Việt / chữ Hán ngoài `[0.7, 4.5]`, (5) đối chiếu số đếm (`check_number_consistency`).

## 1. Tổng hợp kết quả trên 400 dòng mẫu (Sau Vòng 3 hoàn chỉnh vs. Vòng 2)

| Nhóm phân loại | Số dòng (Vòng 3) | Tỷ lệ / 400 | So với Vòng 2 | Diễn giải trung thực |
| :--- | ---: | ---: | ---: | :--- |
| Sạch hoàn toàn (0 cờ tự động) | **345** | **86.25%** | `+24` (`321 → 345`) | Đủ Hán–Âm–Việt, khớp số chữ/âm tiết, không lệch từ điển, không rò rỉ |
| Cờ giả / trường hợp hợp lệ | **17** | **4.25%** | `+2` | Dóng hàng đúng; bị bắt do số đếm/dịch chữ Việt (`7`), dịch cô đọng (`5`), tên điệu/chú thích ngoặc (`3`) hoặc từ điển nền (`2`) |
| Khuyết bản in gốc (`VPO_03 PDF 25`) | **4** | **1.00%** | *(tách riêng từ Vòng 2)* | `VPO_03 L122, L125, L126, L133` thuộc *Thiền tông chỉ nam tự*; trang 25 bản in gốc trắng nên giữ trống `Dịch âm` |
| Nhiễu OCR đơn lẻ (vẫn khớp câu) | **30** | **7.50%** | `-11` (`41 → 30`) | Bốn cột dóng đúng vị trí câu, nhưng OCR rớt/lẫn 1–2 ký tự đầu hoặc cuối dòng |
| **Lỗi thực chất cần lưu tâm** | **4** | **1.00%** | **`-19` (`23 → 4`)** | Giảm từ `5.75%` xuống **`1.00%`**: đã sửa dứt điểm cả 6 lỗi trước đó (`VPO_02 L301, L829`; `VPO_03 L678, L1863, L3253, L5979`); còn `4` ca lộ ra sau khi dịch chỉ số (`VPO_02 L1069`; `VPO_03 L4356, L4378, L5603`) |
| **Tổng số dòng có >= 1 cờ thô** | **55** | **13.75%** | **`-24` (`79 → 55`)** | Tổng số dòng kích hoạt ít nhất 1 quy tắc nghiêm ngặt (`55/400`) |

### Phân bố theo thành viên (mỗi người 100 dòng mẫu)

| Thành viên | Phân tầng `VPO_01 / 02 / 03` | Tổng mẫu | Sạch (0 cờ) | Cờ giả | Khuyết PDF 25 | Nhiễu OCR (khớp câu) | Lỗi thực chất |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Phạm Chấn Khoa (`khoa`) | `11 / 21 / 68` | 100 | 85 | 4 | 4 | 7 | 0 |
| Trần Trung Hiếu (`hieu`) | `14 / 25 / 61` | 100 | 85 | 5 | 0 | 9 | 1 |
| Lê Gia Khánh (`khanh`) | `13 / 22 / 65` | 100 | 90 | 3 | 0 | 5 | 2 |
| Cái Hoàng Bảo Kin (`kin`) | `15 / 24 / 61` | 100 | 85 | 5 | 0 | 9 | 1 |

### Phân bố theo bộ sách & loại cờ thô

- **Theo bộ sách**: `VPO_01`: `10/53` (`18,87%`), `VPO_02`: `6/92` (`6,52%`), `VPO_03`: `39/255` (`15,29%`).
- **Theo loại cờ thô** *(một dòng có thể kích hoạt nhiều cờ)*: `PA_LEN_MISMATCH = 37`, `LOW_PHONETIC_CONF = 23`, `NUMBER_MISMATCH = 9`, `LENGTH_RATIO = 6`, `EMPTY_PHIEN_AM = 4`, `TYPE_B_LEAKAGE = 0`, `EMPTY_HAN = 0`, `EMPTY_VIET = 0`.
- **Nhận xét thẳng thắn**: Sau khi bổ sung 6 cụm sửa cuối (`173 → 179` cụm trong `config/polish_review.json`), cả 6 ca lỗi thực chất ở lượt rà trước đều đã được khắc phục sạch theo ảnh scan gốc; tỷ lệ lỗi thực chất trên mẫu 400 dòng giảm tiếp từ `1,50%` (`6/400`) xuống **`1,00%` (`4/400`)**, chỉ còn 1 ca ranh giới ghép câu (`VPO_03 L4356`), 1 ca khuyết nửa sau Dịch nghĩa (`VPO_02 L1069`) và 2 ca OCR rớt 3–4 chữ Hán đơn lẻ (`VPO_03 L4378, L5603`).

## 2. Danh sách 4 dòng lỗi thực chất & 4 dòng khuyết bản in PDF 25 trong mẫu

| # | Sách & Dòng | Thành viên | PDF (H→V) | Cờ tự động | Phân loại rà | Nhận xét cụ thể | Hán (trích) |
| ---: | :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| 3 | `VPO_03 L122` | `khoa` | `23→93` | `EMPTY_PHIEN_AM, PA_LEN_MISMATCH(5!=0)` | Khuyết bản in PDF 25 | *Thiền tông chỉ nam tự*; trang 25 bản in gốc trắng nên không có Dịch âm | 允為人君者。 |
| 4 | `VPO_03 L125` | `khoa` | `23→27` | `EMPTY_PHIEN_AM, PA_LEN_MISMATCH(9!=0)` | Khuyết bản in PDF 25 | *Thiền tông chỉ nam tự*; trang 25 bản in gốc trắng nên không có Dịch âm | 今天下欲逃陛下歸之。 |
| 5 | `VPO_03 L126` | `khoa` | `23→27` | `EMPTY_PHIEN_AM, PA_LEN_MISMATCH(8!=0)` | Khuyết bản in PDF 25 | *Thiền tông chỉ nam tự*; trang 25 bản in gốc trắng nên không có Dịch âm | 則陛下安得不歸哉 |
| 6 | `VPO_03 L133` | `khoa` | `23→651` | `EMPTY_PHIEN_AM, PA_LEN_MISMATCH(12!=0)` | Khuyết bản in PDF 25 | *Thiền tông chỉ nam tự*; trang 25 bản in gốc trắng nên không có Dịch âm | 問道。及諸大教等經。無不參究 |
| 24 | `VPO_02 L1069` | `hieu` | `330→330` | `LENGTH_RATIO(0.69, han=13, viet=9)` | Lỗi thực chất (cụt Dịch nghĩa) | Khuyết nửa sau `Dịch nghĩa` ứng với vế *楓陛彤弓湛露* | 陽光和煦承恩貺楓陛彤弓湛露 |
| 38 | `VPO_03 L4356` | `khanh` | `607→607` | `PA_LEN_MISMATCH(10!=11)` | Lỗi thực chất (lệch ranh giới) | *Điếu tẩu*: lẫn *nhập bích vân hàn* từ dòng trước và gộp vế 3–4 | 幾薄餌懸那重桐江金釣 |
| 39 | `VPO_03 L4378` | `khanh` | `611→611` | `PA_LEN_MISMATCH(2!=5)` | Lỗi thực chất (rớt 3/5 chữ Hán) | OCR rớt *巒雲雜瘴*, chỉ còn *結煙* nhưng 3 cột Việt dóng đúng câu | 結煙 |
| 50 | `VPO_03 L5603` | `kin` | `782→782` | `PA_LEN_MISMATCH(4!=7), LOW_PHONETIC_CONF(0.03)` | Lỗi thực chất (rớt 3/7 chữ Hán) | OCR rớt *嵐似青山*, chỉ còn *山山似雲* nhưng 3 cột Việt dóng đúng câu | 山山似雲 |

*(Toàn bộ 55 dòng có cờ đã được lưu chi tiết kết quả chạy tự động tại `/tmp/audit_400_results.json`; trong đó 17 dòng cờ giả và 30 dòng nhiễu OCR đơn lẻ đã khớp đúng câu giữa 4 cột.)*

## 3. Xác nhận đối soát chéo thủ công (4 thành viên)

| Thành viên | Phần mẫu kiểm tra | Đã đối soát bản in gốc? | Chữ ký / Ghi chú ngày |
| :--- | :--- | :---: | :--- |
| Phạm Chấn Khoa (`khoa`) | 100 dòng (`15` dòng có cờ: `#1–#15`) | [ ] Chưa xác nhận tay (AI + script đã rà) | |
| Trần Trung Hiếu (`hieu`) | 100 dòng (`15` dòng có cờ: `#16–#30`) | [ ] Chưa xác nhận tay (AI + script đã rà) | |
| Lê Gia Khánh (`khanh`) | 100 dòng (`10` dòng có cờ: `#31–#40`) | [ ] Chưa xác nhận tay (AI + script đã rà) | |
| Cái Hoàng Bảo Kin (`kin`) | 100 dòng (`15` dòng có cờ: `#41–#55`) | [ ] Chưa xác nhận tay (AI + script đã rà) | |
