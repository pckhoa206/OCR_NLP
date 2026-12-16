# VPO_01 Hán Văn Tinh Túy

## 1. Kiểm kê nguồn

- **Ấn bản và tệp nguồn.** *Hán Văn Tinh Túy* của Lãng Nhân (Phùng Tất Đắc). Tài liệu môn học cấp là bản PDF scan 386 trang, tên tệp “Hán văn tinh tuý - Lãng Nhân.pdf”.
- **Ánh xạ và phạm vi.** Số trang PDF = số trang sách + 6. Xử lý trang sách 1–375 (PDF 7–381), đủ **375 trang OCR và 375 trang đầu vào dóng hàng**. Trong đó có 187 trang PDF chẵn mang phần chữ Hán (PDF 8–380). Trang lẻ đối diện chứa tiêu đề hoặc dịch thơ.
- **Loại trừ và khuyết bản dịch.** PDF 1–6 là bìa và lời nói đầu. PDF 382–386 (trang sách 376–380) là mục lục cuối sách. Các bài thiếu bản dịch nghĩa vẫn được giữ với ô Dịch nghĩa trống, chẳng hạn *Thạch Hào lại* (PDF 100) và *Thu dạ hoài ngâm* (PDF 367–381).

## 2. Thống kê và tự kiểm tra

| Chỉ số | Số lượng |
| --- | ---: |
| Cặp nội dung, không tính tiêu đề | **1.147** |
| Dòng tiêu đề bài | 25 |
| Tổng dòng trong TSV và dữ liệu Excel | 1.172 |
| Dòng Hán trong han.txt, gồm tiêu đề | 1.172 |
| Dòng Việt trong viet.txt, gồm tiêu đề | 1.172 |
| Cặp nội dung có dịch nghĩa hoặc dịch thơ | 1.141 |
| Dòng nội dung có cờ QA tự động | 29/1.147 (2,53%) |

Bảng TSV và sheet `DONG_HANG` trong Excel khớp từng ô. Hai tệp sạch khớp từng dòng với TSV. `viet.txt` ưu tiên dịch nghĩa, rồi dịch thơ, rồi dịch âm theo từng dòng. Tệp `qa_report.json` ghi **0 dòng thiếu vế, 0 lỗi định dạng và 0 cờ sót ký hiệu chú thích**. Tính cả tiêu đề, có 30/1.172 (2,56%) dòng được gắn cờ tự động.

## 3. Phương pháp dóng hàng

### 3.1. Công cụ, mô hình và dữ liệu

**Đầu vào.** Ảnh từ bản PDF scan và JSON OCR có văn bản, tọa độ hộp chữ theo từng trang.

- **PyMuPDF** xuất ảnh PNG ở 300 DPI theo số trang PDF. **OpenCV và Pillow** hỗ trợ xử lý ảnh và vùng đọc.
- **PaddleOCR** (`chinese_cht`) đọc chữ Hán phồn thể. **VietOCR** (`vgg_transformer`) đọc phiên âm Quốc ngữ và bản dịch tiếng Việt. Hai mô hình được chọn theo hệ chữ của từng vùng.
- **Python** làm sạch, tách tác phẩm, dóng hàng và xuất dữ liệu đồng bộ.

**Đầu ra.** Mã Python làm sạch và dóng từ JSON OCR đã lưu. Bảng kết quả có bốn cột theo thứ tự Hán, Dịch âm, Dịch nghĩa và Dịch thơ, với dòng tiêu đề đặt trước từng bài. TSV dùng UTF-8, không có hàng tên cột. Excel OpenXML có hai sheet `DONG_HANG` và `THONG_KE`. Văn bản sạch gồm hai tệp UTF-8 NFC, mỗi tệp một ngôn ngữ và cùng thứ tự với TSV.

### 3.2. Cách dóng và lý do lựa chọn

Trang chẵn đã đặt các khối Hán, dịch âm và dịch nghĩa cạnh nhau. Trang lẻ tiếp theo thường mang bản dịch thơ của cùng bài. Vì vậy, nhóm dóng theo cặp trang để giữ đúng phạm vi của từng bản dịch.

1. Đọc các bộ ba Hán–âm–nghĩa từ bố cục OCR của trang chẵn. Nếu JSON thiếu bộ ba, ghép các danh sách theo thứ tự dòng. Dùng từ điển âm Hán–Việt và tập chữ dễ nhầm hình dạng để hỗ trợ sửa chữ khi số chữ Hán bằng số âm tiết. Chiếu dấu câu từ bản phiên âm lên vế Hán khi có căn cứ.
2. Ghép thơ dịch của trang lẻ kế tiếp theo thứ tự nếu hai vế có cùng số dòng. Khi lệch số dòng, dùng quy hoạch động xét thứ tự, độ dài, điểm neo từ vựng và tọa độ dọc khi đủ dữ liệu. Có thể gom nhiều dòng dịch thơ vào cùng ô bằng ` / ` hoặc để trống hàng chưa có bản dịch.

### 3.3. Kiểm chứng, rủi ro và phương án dự phòng

Chạy kiểm tra bốn cột, so từng ô giữa TSV và Excel, rồi so từng dòng của hai tệp sạch với TSV. Báo cáo QA đánh dấu các dấu hiệu như lệch độ dài hoặc số đếm. Các cờ dùng để chọn dòng đối chiếu, còn đánh giá sai nghĩa cần đọc các vế tương ứng trên bản in.

Khi thơ dịch khác số dòng hoặc thiếu tọa độ OCR, kiểm tra cả hai trang đối diện trước khi tách hoặc gộp lại dòng. Với lỗi chữ gần hình dạng, dùng âm đọc để khoanh vùng rồi đọc lại bản in. Giữ ô trống khi bản in thiếu bản tương ứng. Dùng `[MASK]` cho chữ Hán không đọc được.

Trong *A-phòng cung phú* (PDF 144–145), ghép hai dòng thơ nói về người Tần và việc không tiếc của vào câu Hán tương ứng. Câu cảm thán đứng riêng trong nguyên văn, còn bản thơ gộp cảm thán với câu tiếp theo. Quy trình cũng chuyển phần phiên âm bị OCR gán vào dịch nghĩa về đúng cột khi âm đọc khớp đủ với đuôi câu Hán.

Lượt đối soát bản in dựng lại **101 dòng nội dung trong 18 cụm**. Tệp `qa_report.json` đánh dấu 32 dòng thân bài cần rà âm đọc Hán–Việt. Tệp QA ghi số dòng TSV của các cụm đã hiệu đính và các dòng cần ưu tiên rà.

Vòng này đọc lại các cặp trang 60–61, 78–79, 86–87, 178–181, 210–213, 238–239 và 244–245. Các thay đổi gồm chuyển câu thơ sang đúng vế trong bài *Giữ gốc cây đợi thỏ* và dóng lại trọn bài *Hữu sở tư*.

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
│   └── viet.txt
├── 04_dong_hang/
│   ├── VPO_01_parallel.tsv
│   ├── VPO_01_parallel.xlsx
│   ├── qa_report.json
│   └── word_coverage_report.json
└── README.md
```

Ảnh PNG được đặt tên theo số trang PDF để tra ngược về bản scan. Hai thư mục `han/` và `viet/` trong `02_ocr_tho/` chứa JSON nhận dạng theo trang.

## 5. Tái lập và đối chiếu từ dữ liệu

1. **Từ ảnh nguồn.** Dùng bản scan nêu ở mục 1 và giữ số trang PDF khi xuất PNG 300 DPI. Nhận dạng với PaddleOCR `chinese_cht` và VietOCR `vgg_transformer`, lưu văn bản và tọa độ theo trang. Có thể bắt đầu từ JSON OCR đi kèm. Khi nhận dạng lại, phiên bản thư viện và trọng số mô hình có thể làm thay đổi kết quả.
2. **Dóng và hiệu đính.** Nhận dạng PDF 7–381 theo thứ tự trang. Ghép nguyên văn, phiên âm và dịch nghĩa trên trang chẵn với thơ dịch ở trang lẻ kế tiếp. Khi lệch số dòng, so hai trang đối diện để xác định chỗ tách hoặc gộp.
3. **Đối chiếu đầu ra.** So bốn cột của TSV với sheet `DONG_HANG` trong Excel, bỏ qua hàng tên cột của Excel. So từng dòng `han.txt` với cột Hán và từng dòng `viet.txt` với bản dịch được chọn theo thứ tự ưu tiên ở mục 2. Kiểm lại tổng số dòng, số tiêu đề và các dòng có cờ QA. Với các dòng nghi lệch, đối chiếu bằng ảnh scan cùng JSON OCR của trang tương ứng.
