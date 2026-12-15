# Zh-Vi Corpus Building

Đồ án Xử lý ngôn ngữ tự nhiên

Xây dựng kho ngữ liệu song ngữ văn học Hán – Việt (thơ ca & văn xuôi) cấp câu/đoạn (dóng hàng Hán - Việt).

---

## 1. Kết quả bàn giao

Ba bộ PDF scan có 1.584 trang OCR. Bản nộp giữ bốn cột **Hán – Dịch âm – Dịch nghĩa – Dịch thơ** và ghi hai cách đếm.

| Bộ | Trang OCR | Trang nạp để dóng hàng | Cặp nội dung | Tiêu đề | Dòng Hán | Dòng Việt | Cờ QA ở thân bài |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [VPO_01](CV04_VPO_01/README.md) | 375 | 375 | 1.147 | 25 | 1.172 | 1.172 | 29/1.147 |
| [VPO_02](CV04_VPO_02/README.md) | 414 | 408 | 2.028 | 177 | 2.205 | 2.205 | 29/2.028 |
| [VPO_03](CV04_VPO_03/README.md) | 795 | 772 | 5.139 | 300 | 5.439 | 5.439 | 180/5.139 |
| **Tổng** | **1.584** | **1.555** | **8.314** | **502** | **8.816** | **8.816** | **238/8.314 (2,86%)** |

Số dòng Hán và Việt tính cả tiêu đề. Trong 8.314 dòng nội dung, 8.304 có dịch nghĩa hoặc dịch thơ và 10 chỉ có dịch âm ở vế Việt.

### Kiểm tra toàn bộ và đối soát bản in

Kiểm tra tự động trên **8.314 dòng nội dung** phát hiện **238 dòng có cờ QA** (2,86%). Các quy tắc xét cấu trúc, độ dài, ký hiệu và số đếm. Một danh sách riêng ghi **689 dòng nghi lệch Hán–âm**. Danh sách này tăng sau vòng sửa 2, vì OCR chữ Hán sai hoặc thiếu chữ làm số âm tiết không khớp số chữ. Hai danh sách có thể trùng nhau.

Đã hiệu đính **736 dòng nội dung trong 64 cụm** dựa trên các trang bản in (vòng 1). Vòng 2 (15/12) dóng lại **423 cụm “sai ghép/ranh”** theo nhận xét của giảng viên: **4.434 dòng cũ thành 4.720 dòng mới**, có `config/realign_review.json` và bảng STT cũ → mới ở [docs/5_CHANGELOG_DONG_HANG.md](docs/5_CHANGELOG_DONG_HANG.md). Số dòng TSV của các cụm này và danh sách ưu tiên đối soát nằm trong `source_review` ở báo cáo QA từng cuốn.

> **Phân công đóng góp**: Khoa `398` trang (`origin/khoa`), Hiếu `397` trang (`origin/hieu`), Khánh `396` trang (`khanh`), Kin `393` trang (`kin`). Chi tiết tại [`docs/3_PHAN_CONG_4_NGUOI.md`](docs/3_PHAN_CONG_4_NGUOI.md).

---

## 2. Cấu Trúc Thư Mục

```text
.
├── main.py                           # CLI: extract, stage, ocr, align, run, validate, web
├── requirements.txt                  # PyMuPDF, openpyxl, Pillow, streamlit (+ tùy chọn GPU)
├── config/
│   ├── book_manifest.json            # Ánh xạ VPO_01..03, lệch trang, phạm vi hợp lệ & loại trừ
│   ├── member_splits.json            # Bảng chia 1.583 trang cho 4 thành viên (+ PDF 7 ở VPO_01)
│   ├── vpo03_reviewed_works.json     # Hiệu đính theo số bài in và trang PDF
│   └── print_review.json            # Cụm dòng đối soát theo bản in của ba cuốn
├── raw_data/                         # (git-ignored) 3 PDF gốc, Thông tin dữ liệu.png, Thiền Tông Chỉ Nam Tự.txt
├── CV04_VPO_01/                      # 01_nguon/, 02_ocr_tho/, 03_text_sach/, 04_dong_hang/, README.md
├── CV04_VPO_02/                      # (tương tự, từ Phần Ba đến đầu Phụ lục 2, PDF 134–547)
├── CV04_VPO_03/                      # (tương tự + bai_03_thien_tong_chi_nam_tu_dich_nghia.txt bù trang 25)
├── src/                              # Các module pipeline: pdf_extractor, ocr_engine, ocr_disambiguator,
│                                     # text_cleaner, phonetic_verifier, work_segmenter, aligner,
│                                     # poetic_aligner, semantic_scorer, word_aligner, exporter_and_qa,
│                                     # workbench_editor, print_review, corpus_pipeline, pipeline_runner
├── web_app/app.py                    # Streamlit CAT Workbench (xem tiến độ, sửa/ghép/xóa, đối soát ảnh)
├── docs/                             # 1_KIEM_KE_NGUON.md, 2_THONG_KE_BO_SUNG.md, 3_PHAN_CONG_4_NGUOI.md,
│                                     # Hướng dẫn dóng hàng Hán-Việt.pdf, Hướng dẫn dóng hàng dịch âm.docx, reference/
└── tests/test_suite.py               # 11 unit & integration tests
```

---

## 3. Phương pháp và quy cách dữ liệu

- **Định dạng 4 cột chuẩn**: `Hán` | `Dịch âm` | `Dịch nghĩa` | `Dịch thơ`. Mỗi bài có **1 dòng tiêu đề riêng** trước thân bài; cột khuyết ở nguyên bản để `""` (như *Thu dạ hoài ngâm* thiếu `Dịch nghĩa`, văn xuôi thiếu `Dịch thơ`).
- **Đồng bộ tệp bàn giao**: `.tsv` (UTF-8, không header, phân tách `\t`) khớp 100% với sheet `DONG_HANG` (hàng 1 là tiêu đề 4 cột) của `.xlsx` kèm sheet `THONG_KE`. `03_text_sach/{han,viet}.txt` chuẩn `UTF-8 NFC`, đồng bộ 1-1 theo dòng với `.tsv` (khi chạy `align`).
| Công đoạn | Công cụ hoặc mô hình | Kết quả |
| --- | --- | --- |
| Trích và chuẩn bị ảnh | PyMuPDF, OpenCV, Pillow | Ảnh PNG 300 DPI và vùng đọc cho OCR |
| OCR chữ Hán | PaddleOCR (`chinese_cht`) | Chữ phồn thể và hộp chữ |
| OCR Quốc ngữ | VietOCR (`vgg_transformer`) | Phiên âm, dịch nghĩa và dịch thơ |
| Dóng hàng và đối soát | Python, từ điển âm Hán–Việt, quy hoạch động, Streamlit | Bảng bốn cột, văn bản sạch và giao diện đối chiếu ảnh |

Quy trình dùng phiên âm để rà lỗi OCR Hán, rồi dóng theo bố cục từng cuốn. Với văn xuôi, thuật toán quy hoạch động cân nhắc độ dài, từ vựng và số đếm. Các cờ QA giúp chọn dòng đối soát ảnh. Đợt hiệu đính dựng lại 736 dòng nội dung trong 64 cụm, có đối chiếu nhiều dòng liền kề khi các cột bị lệch. Pipeline áp dụng các cụm theo chuỗi Hán khớp duy nhất, kiểm tra ranh giới cụm và tính lại vị trí tiêu đề. Phần cuối bài *Thầy trò hỏi đáp* được khôi phục trực tiếp từ các trang PDF 493–495 của VPO_03. QA ghi riêng các vị trí nghi lệch Hán–âm để ưu tiên rà soát.

Xem quy trình theo từng cuốn trong [VPO_01](CV04_VPO_01/README.md), [VPO_02](CV04_VPO_02/README.md) và [VPO_03](CV04_VPO_03/README.md).

---

## 4. Tái lập và kiểm tra

Chạy lệnh từ thư mục gốc. Cài phụ thuộc bằng `python -m pip install -r requirements.txt`. Bước dóng hàng dùng JSON OCR đã lưu, cấu hình, các cụm đối soát bản in và bản dịch nghĩa bổ sung của VPO_03. Giữ cả các tệp đó khi tái lập. Trích ảnh toàn bộ cần các PDF gốc do môn học cấp. Chạy lại OCR từ ảnh cần thêm PaddleOCR phồn thể và VietOCR, với phụ thuộc GPU theo môi trường chạy.


```powershell
python -X utf8 main.py extract --member khanh --dpi 300   # Trích xuất ảnh 300 DPI theo thành viên (khoa/hieu/khanh/kin)
python -X utf8 main.py align --book ALL                   # Dóng hàng 4 cột từ toàn bộ JSON trong 02_ocr_tho/
python -X utf8 main.py validate                           # Kiểm định QA & đối chiếu TSV == XLSX trên CV04_VPO_01..03
python -X utf8 -m unittest discover -s tests -v           # Chạy 11 bài test tự động (cô lập trong thư mục tạm)
python -X utf8 main.py web                                # Mở giao diện Streamlit CAT Workbench
```

> **Lưu ý**: Không chạy `python -X utf8 main.py run` trên thư mục gốc vì lệnh này ghi đè `CV04_VPO_01..03/` bằng bộ dữ liệu mẫu Pilot (`32/8/15` dòng).

---

## 5. Định Dạng Bài Nộp

### 5.1. Nộp gì?

Thông báo yêu cầu dữ liệu và một báo cáo dưới 5 trang. Dữ liệu được tổ chức theo ba mã tác phẩm. Kho GitHub lưu phần mã và cấu hình tái lập, README của từng bộ và các ghi chép kiểm kê. [Báo cáo PDF](docs/CV04_Report.pdf)

### 5.2. Cấu trúc mỗi thư mục `CV04_VPO_0x/`

```text
CV04_VPO_0x/
├── 01_nguon/        # Ảnh scan gốc (PNG 300 DPI, đặt tên theo số trang PDF)
├── 02_ocr_tho/      # Kết quả OCR thô: han/*.json, viet/*.json
├── 03_text_sach/    # han.txt, viet.txt (UTF-8 NFC, mọi bài chung 1 file, có tiêu đề bài)
├── 04_dong_hang/    # VPO_0x_parallel.tsv + VPO_0x_parallel.xlsx (+ qa_report.json)
└── README.md        # Phương pháp, công cụ, số liệu thống kê
```

### 5.3. Yêu cầu file dóng hàng (`04_dong_hang/`)

- **Tên file**: `<MA_TAC_PHAM>_parallel.tsv` và `<MA_TAC_PHAM>_parallel.xlsx`.
- **4 cột cố định**: `Hán` | `Dịch âm` | `Dịch nghĩa` | `Dịch thơ`; cột nào nguyên bản không có thì để trống.
- **Tiêu đề bài**: Mỗi bài có 1 dòng tiêu đề riêng ngay trước nội dung, các thành phần đặt đúng cột.
- **`.tsv`**: UTF-8, mỗi dòng có bốn trường phân cách bằng ba ký tự tab, không chứa hàng tên cột.
- **`.xlsx`**: Sheet `DONG_HANG` (hàng 1 là tên 4 cột), nội dung khớp 100% với `.tsv`; không gộp ô, không dòng trống, không cột STT.
- **Chữ mờ/khuyết**: Đánh dấu [MASK] theo ảnh nguồn. Các hiệu đính được ghi theo trang trong [cấu hình nguồn](config/book_manifest.json) và theo cụm trong [các bản hiệu đính](config/print_review.json).

### 5.4. Chỉ tiêu & quy tắc đóng gói

- **Số lượng**: Mục tiêu 8.000 cặp toàn nhóm và 2.000 cặp mỗi người. Bản dữ liệu hiện có **8.816 dòng gồm tiêu đề** và **8.314 dòng nội dung**. Bỏ 71 dòng nội dung trùng thì còn **8.243 cặp hợp lệ**. Số cặp theo người xem ở [docs/5_CHANGELOG_DONG_HANG.md](docs/5_CHANGELOG_DONG_HANG.md).
- **Chất lượng**: Khi đối soát, tính tỷ lệ trên các cặp đã kiểm tra hợp lệ. Theo đề, ngưỡng nghiệm thu là không quá 30%, mục tiêu nội bộ không quá 20%. Các lỗi phát hiện phải được sửa và rà trường hợp tương tự. Tỷ lệ cờ tự động và số dòng tiêu đề được báo trong sheet THONG_KE và qa_report.json.
- **Không chứa**: mật khẩu, token/API key (`kaggle.json`, `.env`), thư mục tạm (`.venv/`, `staging/`, `__pycache__/`).
- **Không đặt tên** kiểu `final`, `final2`, `final_new`.
- **Hạn nộp** theo thông báo là 23h59 ngày 30/11/2026. ZIP gồm dữ liệu và một báo cáo dưới 5 trang. Tên ZIP theo mẫu `MãĐềTài_MSV1_MSV2_MSV3_MSV4.zip`, với MSSV nhóm trưởng đứng đầu rồi đến các thành viên theo thứ tự đăng ký. [Báo cáo PDF](docs/CV04_Report.pdf)
