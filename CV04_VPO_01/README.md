# VPO_01 Hán Văn Tinh Túy

## 1. Kiểm kê nguồn

- **Ấn bản và tệp nguồn.** *Hán Văn Tinh Túy* của Lãng Nhân (Phùng Tất Đắc). Tài liệu môn học cấp là bản PDF scan 386 trang, tên tệp “Hán văn tinh tuý - Lãng Nhân.pdf”.
- **Ánh xạ và phạm vi.** Số trang PDF = số trang sách + 6. Xử lý trang sách 1–375 (PDF 7–381), đủ **375 trang OCR và 375 trang đầu vào dóng hàng**. Trong đó có 187 trang PDF chẵn mang phần chữ Hán (PDF 8–380). Trang lẻ đối diện chứa tiêu đề hoặc dịch thơ.
- **Loại trừ và khuyết bản dịch.** PDF 1–6 là bìa và lời nói đầu. PDF 382–386 (trang sách 376–380) là mục lục cuối sách. Các bài thiếu bản dịch nghĩa vẫn được giữ với ô Dịch nghĩa trống, chẳng hạn *Thạch Hào lại* (PDF 100) và *Thu dạ lữ hoài ngâm* (PDF 367–381).

## 2. Thống kê và tự kiểm tra (Sau đợt đối chiếu cuối)

| Chỉ số | Số lượng |
| --- | ---: |
| Cặp nội dung, không tính tiêu đề | **1.152** |
| Cặp hợp lệ sau khi loại trùng | 1.152 |
| Dòng tiêu đề bài | 25 |
| Tổng dòng trong TSV và dữ liệu Excel | 1.177 |
| Số dòng trong mỗi tệp `03_text_sach/*.txt` (gồm tiêu đề) | 1.177 |
| Cặp nội dung có dịch nghĩa hoặc dịch thơ | 1.152 |
| Dòng nội dung có cờ QA tự động | 21/1.152 (1,82%) |

Bảng TSV và sheet `DONG_HANG` trong Excel khớp từng ô. Bốn tệp văn bản sạch (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`) ở chuẩn UTF-8 NFC khớp từng dòng với 4 cột của TSV. Tệp `qa_report.json` ghi **0 dòng thiếu vế, 0 lỗi định dạng và 0 cờ sót ký hiệu chú thích**. Tính cả tiêu đề, có 22/1.177 (1,87%) dòng kích hoạt cờ QA tự động (bộ lọc cảnh báo độ dài/số đếm, không đồng nhất với tỷ lệ lỗi thật). Sau đợt đối chiếu cuối (`config/ocr_corrections.json`, 2.225 bản sửa theo ảnh scan), số cờ lệch Hán–âm giảm về **0**.

## 3. Phương pháp dóng hàng

### 3.1. Công cụ, mô hình và dữ liệu

**Đầu vào.** Ảnh từ bản PDF scan và JSON OCR có văn bản, tọa độ hộp chữ theo từng trang.

- **PyMuPDF** xuất ảnh PNG ở 300 DPI theo số trang PDF. **OpenCV và Pillow** hỗ trợ xử lý ảnh và vùng đọc.
- **PaddleOCR** (`chinese_cht`) đọc chữ Hán phồn thể. **VietOCR** (`vgg_transformer`) đọc dịch âm Quốc ngữ và bản dịch tiếng Việt. Hai mô hình được chọn theo hệ chữ của từng vùng.
- **Python** làm sạch, tách tác phẩm, dóng hàng và xuất dữ liệu đồng bộ.

**Đầu ra.** Mã Python làm sạch và dóng từ JSON OCR đã lưu. Bảng kết quả có bốn cột theo thứ tự `Hán`, `Dịch âm`, `Dịch nghĩa` và `Dịch thơ`, với dòng tiêu đề đặt trước từng bài. TSV dùng UTF-8, không có hàng tên cột. Excel OpenXML có hai sheet `DONG_HANG` và `THONG_KE`. Thư mục `03_text_sach/` tách riêng 4 tệp `han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt` theo chuẩn UTF-8 NFC và khớp 1–1 từng dòng với TSV. Tệp `VPO_01_provenance.tsv` lưu ánh xạ từng dòng về trang PDF Hán/Việt và thành viên phụ trách.

### 3.2. Cách dóng và lý do lựa chọn

Trang chẵn đã đặt các khối Hán, dịch âm và dịch nghĩa cạnh nhau. Trang lẻ tiếp theo thường mang bản dịch thơ của cùng bài. Vì vậy, nhóm dóng theo cặp trang để giữ đúng phạm vi của từng bản dịch.

1. Đọc các bộ ba Hán–âm–nghĩa từ bố cục OCR của trang chẵn. Nếu JSON thiếu bộ ba, ghép các danh sách theo thứ tự dòng. Dùng từ điển âm Hán–Việt và tập chữ dễ nhầm hình dạng để hỗ trợ sửa chữ khi số chữ Hán bằng số âm tiết. Chiếu dấu câu từ bản dịch âm lên vế Hán khi có căn cứ.
2. Ghép thơ dịch của trang lẻ kế tiếp theo thứ tự nếu hai vế có cùng số dòng. Khi lệch số dòng, dùng quy hoạch động xét thứ tự, độ dài, điểm neo từ vựng và tọa độ dọc khi đủ dữ liệu. Có thể gom nhiều dòng dịch thơ vào cùng ô bằng ` / ` hoặc để trống hàng chưa có bản dịch.

### 3.3. Kiểm chứng, rủi ro và phương án dự phòng

Chạy kiểm tra bốn cột, so từng ô giữa TSV và Excel, rồi so từng dòng của bốn tệp văn bản sạch với TSV. Báo cáo QA và `detect_drift.py` rà các chuỗi lệch độ dài/âm đọc, rò rỉ chú thích và dồn đoạn.

Qua 3 vòng hiệu đính bản in gốc (`print_review.json`, `realign_review.json`, `polish_review.json`), tổng cộng **109 cụm** (gồm **656 lượt dòng nội dung**, riêng Vòng 3 bổ sung 14 cụm từ ảnh PDF 112–217 để tách các câu bị gộp ở *Đằng Vương các*, *A-phòng cung phú* và loại chú thích lẫn vào Dịch âm) đã được kiểm chứng với bản in gốc. Tệp `qa_report.json` ghi nhận **0 lỗi cấu trúc**, `detect_drift.py` đạt **0/0/0/0** (`phonetic_drift_runs_ge3 = 0`, `type_b_leakages = 0`, `type_c_dumps = 0`, `page_boundary_issues = 0`).

## 4. Cấu trúc thư mục

```text
CV04_VPO_01/
├── 01_nguon/
│   └── *.png
├── 02_ocr_tho/
│   ├── han/
│   ├── viet/
│   ├── ocr_results.jsonl
│   └── ocr_run_summary.json
├── 03_text_sach/
│   ├── han.txt
│   ├── dich_am.txt
│   ├── dich_nghia.txt
│   └── dich_tho.txt
├── 04_dong_hang/
│   ├── VPO_01_parallel.tsv
│   ├── VPO_01_parallel.xlsx
│   ├── VPO_01_provenance.tsv
│   ├── qa_report.json
│   └── word_coverage_report.json
└── README.md
```

Ảnh PNG được đặt tên theo số trang PDF để tra ngược về bản scan. Hai thư mục `han/` và `viet/` trong `02_ocr_tho/` chứa JSON nhận dạng theo trang.

## 5. Tái lập và đối chiếu từ dữ liệu

1. **Từ ảnh nguồn.** Dùng bản scan nêu ở mục 1 và giữ số trang PDF khi xuất PNG 300 DPI. Nhận dạng với PaddleOCR `chinese_cht` và VietOCR `vgg_transformer`, lưu văn bản và tọa độ theo trang. Có thể bắt đầu từ JSON OCR đi kèm.
2. **Dóng và hiệu đính.** Chạy `python3 main.py align --book VPO_01` để tạo lại toàn bộ đầu ra từ `02_ocr_tho/` và các bảng hiệu đính chuẩn hóa trong `config/`.
3. **Đối chiếu đầu ra.** Chạy `python3 main.py validate` và `python3 tools/detect_drift.py`; đối chiếu 4 cột của TSV với sheet `DONG_HANG` trong Excel và 4 tệp `03_text_sach/*.txt` (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`).

Ở đợt trước, nhóm đã đối chiếu 33 dải theo ảnh gốc. Xem [Ghi chú bản in](../docs/GHI_CHU_BAN_IN.xlsx) và [Lịch sử sửa theo dòng](../docs/LICH_SU_SUA_STT.xlsx).

## Đối chiếu ngày 23/12

Bảng rà có 25 dải, gồm 50 dòng khi tính cả ngữ cảnh. Gộp 601–602 thành 601 và tách 667 thành 666–667. Câu “Chẳng giúp bác được gì.” nay ở 614. Dòng 811 chứa lời về cha mẹ, dòng 812 chứa lời về triều thần. Bốn cụm được áp dụng sau khi hiệu đính ô.

## Đối chiếu ô trống ngày 25/12

Nhóm soi ảnh các ô Dịch nghĩa và Dịch thơ còn trống. Có 24 dòng được chép thêm câu dịch, phần lớn vì bài thơ dịch qua trang.

| Dòng TSV | PDF | Phần chép thêm |
| --- | --- | --- |
| 346, 988 | 130, 330 | Dịch nghĩa |
| 691–694, 758 | 240–241, 258–259 | Dịch thơ *Vi quân nan (hạ)* |
| 723–724 | 248–249 | Dịch thơ đoạn Thanh Thái và Lý Tùng |
| 733, 735, 737–738 | 252–253 | Dịch thơ đoạn Tề Hoàn Công và Lưu Bị |
| 773–777 | 262–263 | Dịch thơ đoạn Lý Tín, Vương Tiễn |
| 805, 808–809 | 270–271 | Dịch thơ đoạn Triệu Quát |
| 923–925 | 312–313 | Dịch thơ *Cầm giả dẫn* |

Các dòng 69, 121, 372, 601, 711 và 726 được sửa theo ảnh. Chỗ sách thật sự không in câu dịch riêng vẫn để trống và có tên trong [Ghi chú bản in](../docs/GHI_CHU_BAN_IN.xlsx).
