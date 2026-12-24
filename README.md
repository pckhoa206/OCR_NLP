# Zh-Vi Corpus Building

Đồ án Xử lý ngôn ngữ tự nhiên

Xây dựng kho ngữ liệu song ngữ văn học Hán – Việt (thơ ca & văn xuôi) cấp câu/đoạn (dóng hàng Hán - Việt).

---

## 1. Kết quả bàn giao

Nhóm đã đối chiếu toàn bộ các dải của 155 mục cần dóng và 62 mục đề xuất bằng ảnh gốc. [Bảng tổng hợp](docs/3_TONG_HOP_SUA_BAI_VA_PHUONG_PHAP.md) giải thích cách tính theo dải và ngoại lệ OCR tại VPO_03 dòng 5962.

Ở đợt bổ sung, nhóm giữ nguyên vị trí các dòng cũ, khôi phục [11 tác phẩm của VPO_03](docs/1_KIEM_KE_NGUON_VA_PHAN_CONG.md) ở dòng 6058–6126, sửa lạc khoản bia và bổ sung hai vế dịch còn thiếu của VPO_02. Tất cả 4.040 dòng đã xác nhận đều giữ nguyên so với bản ngay trước khi bổ sung.

Ngày 25/12, nhóm đối chiếu lại bảng với mục lục in và soi ảnh ở những ô trống có dấu hiệu bị sót. Kết quả thêm 171 dòng gồm bảy bài của VPO_03 (bài 67, 68, 72, 74, 109, 207, 330) và bài từ thứ nhất trên biển gỗ nhà thờ họ Nguyễn Huy của VPO_02. VPO_01 có thêm câu dịch ở 24 ô trống hoặc chép thiếu. Mười bốn bài VPO_03 in hai bản dịch thơ nay có đủ cả hai. Bảng đối chiếu ghi vị trí trang PDF cho cả 8.530 STT. Nhóm cũng rút hai mẫu mới, so bảng với một bộ OCR thứ hai và sửa 402 ô theo ảnh. Xem [mục R9](docs/3_TONG_HOP_SUA_BAI_VA_PHUONG_PHAP.md).

Đợt 23/12 dùng [bảng tra cứu](docs/DOI_CHIEU_TUNG_DONG.xlsx), trang RA_SOAT. Có 94 dải với 196 vị trí kể cả ngữ cảnh. Nhóm giữ ranh của 4.094 dòng đã khớp, hiệu đính riêng 15 ô theo ảnh (5 ô đợt đối chiếu và 10 ô đợt quét cặp chữ–âm). Phần ghi chú liệt kê 31 vị trí bản in lược hoặc khuyết. Khi tái tạo, bảy cụm trong `polish_review.json` chạy sau các thao tác OCR để giữ nguyên địa chỉ của từng ô.

Ba bộ PDF scan có **1.600 trang OCR** (`1.570` trang đầu vào dóng hàng). Bản nộp giữ bốn cột **Hán – Dịch âm – Dịch nghĩa – Dịch thơ** và tách riêng 4 tệp văn bản sạch (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`).

| Bộ | Trang OCR | Trang nạp để dóng hàng | Cặp nội dung | Tiêu đề | Tổng dòng (gồm tiêu đề) | Cặp hợp lệ (bỏ trùng) | Cờ QA ở thân bài |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [VPO_01](CV04_VPO_01/README.md) | 375 | 375 | 1.152 | 25 | 1.177 | 1.152 | 21/1.152 (1,82%) |
| [VPO_02](CV04_VPO_02/README.md) | 414 | 408 | 2.079 | 179 | 2.258 | 2.076 | 4/2.079 (0,19%) |
| [VPO_03](CV04_VPO_03/README.md) | 811 | 787 | 5.946 | 347 | 6.293 | 5.776 | 25/5.946 (0,42%) |
| **Tổng** | **1.600** | **1.570** | **9.177** | **551** | **9.728** | **9.004** | **50/9.177 (0,54%)** |

Toàn bộ `9.177` dòng nội dung đều có ít nhất một cột `Dịch nghĩa` hoặc `Dịch thơ` (riêng *Thạch Hào lại* và *Thu dạ lữ hoài ngâm* ở `VPO_01` để trống `Dịch nghĩa` theo đúng bản in).

### Kiểm tra toàn bộ và đối soát bản in (Sau đợt đối chiếu cuối)

- **Kiểm tra tự động & quét lệch (`detect_drift.py`)**: `0` lỗi cấu trúc/thiếu vế/định dạng; cả 3 cuốn đạt **`0 / 0 / 0 / 0`** (0 cụm lệch Hán–âm liên tiếp ≥3, 0 rò rỉ tiểu sử Type B, 0 dồn đoạn Type C, 0 lỗi ranh giới trang `VPO_02`, 0 dòng Hán vỡ/rớt chữ; cờ lệch Hán–âm của cả 3 sách đạt **`0`**). Trên `9.728` dòng (gồm tiêu đề) chỉ còn `54` dòng kích hoạt cờ QA tự động (**`0,56%`**; riêng thân bài `50/9.177` = **`0,54%`**).
- **Hiệu đính 4 vòng**: Vòng 1 (`config/print_review.json`, `64` cụm), Vòng 2 (`config/realign_review.json`, `451` cụm phủ `3.649/3.649` dòng sai ghép/ranh + khôi phục Batch A `VPO_03` PDF `688–703`), Vòng 3 (`config/polish_review.json`, `213` cụm trên 3 cuốn + đổi `phien_am.txt` → `dich_am.txt`), và **Vòng 4 (`config/ocr_corrections.json`, `12.733` bản sửa đối chiếu ảnh scan: VPO_01 `2.277`, VPO_02 `1.632`, VPO_03 `8.824`)**.
- **Kiểm toán mẫu ngẫu nhiên đối chiếu ảnh scan (Vòng 4)**: cột Hán và Dịch âm giảm từ `8,3%` (`50/600`) xuống `6,0%` (`18/300`, CI 95%: `3,8–9,3%`); mẫu cuối Vòng 4 soi **cả 4 cột** có `8,7%` dòng sai nội dung (`13/150`, Wilson CI 95%: `5,1–14,3%`), hoặc `12,0%` nếu tính cả lỗi dấu câu nhỏ. Hai mẫu ngày 25/12 có `8,0%` (`12/150`, CI 95%: `4,6–13,5%`) và **`10,7%`** (`16/150`, CI 95%: `6,7–16,6%`) dòng sai nội dung, không có dòng ghép sai vị trí. Các lỗi tìm thấy đã được sửa sau khi đo. Chi tiết tại [`docs/LICH_SU_SUA_STT.xlsx`](docs/LICH_SU_SUA_STT.xlsx), [`docs/2_KIEM_TOAN_CHAT_LUONG.md`](docs/2_KIEM_TOAN_CHAT_LUONG.md) và [`docs/3_TONG_HOP_SUA_BAI_VA_PHUONG_PHAP.md`](docs/3_TONG_HOP_SUA_BAI_VA_PHUONG_PHAP.md).

> **Phân công đóng góp (4/4 thành viên đạt ≥ 2.000 cặp hợp lệ)**: Khoa `2.185` cặp (`334` trang OCR), Hiếu `2.196` cặp (`368` trang OCR), Khánh `2.385` cặp (`489` trang OCR), Kin `2.238` cặp (`409` trang OCR). Chi tiết tại [`docs/SAN_LUONG_THANH_VIEN.xlsx`](docs/SAN_LUONG_THANH_VIEN.xlsx) và [`docs/1_KIEM_KE_NGUON_VA_PHAN_CONG.md`](docs/1_KIEM_KE_NGUON_VA_PHAN_CONG.md).

---

## 2. Cấu Trúc Thư Mục

```text
.
├── main.py                           # CLI: extract, stage, ocr, align, run, validate, web
├── requirements.txt                  # PyMuPDF, openpyxl, Pillow, streamlit (+ tùy chọn GPU)
├── config/
│   ├── book_manifest.json            # Ánh xạ VPO_01..03, lệch trang, phạm vi hợp lệ & loại trừ
│   ├── member_splits.json            # Bảng chia 1.600 trang cho 4 thành viên
│   ├── vpo03_reviewed_works.json     # Hiệu đính theo số bài in và trang PDF
│   ├── print_review.json             # Hiệu đính Vòng 1 theo bản in của ba cuốn
│   ├── realign_review.json           # Hiệu đính Vòng 2 (451 cụm dóng lại toàn bộ sai ghép/ranh)
│   ├── polish_review.json            # Hiệu đính Vòng 3 (204 cụm trước khi sửa ô và 9 cụm sau khi sửa ô)
│   ├── source_gaps.tsv               # Các lớp văn bản khuyết hoặc lược trong nguồn
│   ├── reviewed_pages.tsv            # Trang nguồn đã xác minh theo dòng mới
│   ├── revision_log.tsv             # Ánh xạ dải dòng và quyết định biên tập
│   └── ocr_corrections.json          # Hiệu đính OCR Vòng 4 (12.733 bản sửa đối chiếu trực tiếp ảnh scan)
├── raw_data/                         # (git-ignored) 3 PDF gốc, Thông tin dữ liệu.png, Thiền Tông Chỉ Nam Tự.txt
├── CV04_VPO_01/                      # 01_nguon/, 02_ocr_tho/, 03_text_sach/, 04_dong_hang/, README.md
├── CV04_VPO_02/                      # (tương tự, từ Phần Ba đến đầu Phụ lục 2, PDF 134–547)
├── CV04_VPO_03/                      # (tương tự + bai_03_thien_tong_chi_nam_tu_dich_nghia.txt bù trang 25)
├── src/                              # Các module pipeline: pdf_extractor, ocr_engine, ocr_disambiguator,
│                                     # text_cleaner, phonetic_verifier, work_segmenter, aligner,
│                                     # poetic_aligner, semantic_scorer, word_aligner, exporter_and_qa,
│                                     # workbench_editor, print_review, corpus_pipeline, pipeline_runner
├── web_app/app.py                    # Streamlit CAT Workbench (xem tiến độ, sửa/ghép/xóa, đối soát ảnh)
├── docs/                             # CV04_Report.{pdf,tex}, SAN_LUONG_THANH_VIEN.xlsx, LICH_SU_SUA_STT.xlsx,
│                                     # DOI_CHIEU_TUNG_DONG.xlsx, GHI_CHU_BAN_IN.xlsx, 1..3_*.md, 2 tệp hướng dẫn
├── tools/                            # detect_drift.py, export_submission_sheets.py
└── tests/test_suite.py               # 20 unit & integration tests
```

---

## 3. Phương pháp và quy cách dữ liệu

- **Định dạng 4 cột chuẩn**: `Hán` | `Dịch âm` | `Dịch nghĩa` | `Dịch thơ`. Mỗi bài có **1 dòng tiêu đề riêng** trước thân bài; cột khuyết ở nguyên bản để `""` (như *Thu dạ hoài ngâm* thiếu `Dịch nghĩa`, văn xuôi thiếu `Dịch thơ`).
- **Đồng bộ tệp bàn giao**: `.tsv` (UTF-8, không header, phân tách `\t`) khớp 100% với sheet `DONG_HANG` (hàng 1 là tiêu đề 4 cột) của `.xlsx` kèm sheet `THONG_KE`. `03_text_sach/{han,dich_am,dich_nghia,dich_tho}.txt` chuẩn `UTF-8 NFC`, đồng bộ 1-1 theo dòng với `.tsv` (khi chạy `align`).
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
python -X utf8 tools/audit_revision.py --snapshot         # Lấy bản đối chiếu từ Git 6414997
python -X utf8 main.py align --book ALL                   # Dóng hàng 4 cột từ toàn bộ JSON trong 02_ocr_tho/
python -X utf8 tools/audit_revision.py                    # Kiểm tra hồi quy khi có đủ ảnh nguồn
python -X utf8 tools/export_submission_sheets.py          # Đồng bộ 4 bảng đối chiếu
python -X utf8 main.py validate                           # Kiểm định QA & đối chiếu TSV == XLSX trên CV04_VPO_01..03
python -X utf8 tools/detect_drift.py                     # Rà cờ lệch trên cả ba cuốn
python -X utf8 -m unittest discover -s tests -v           # Chạy 20 bài test tự động (chạy trong thư mục tạm)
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
├── 03_text_sach/    # han.txt, dich_am.txt, dich_nghia.txt, dich_tho.txt (UTF-8 NFC, khớp từng dòng với TSV)
├── 04_dong_hang/    # TSV, XLSX, provenance, qa_report.json, word_coverage_report.json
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

Khi đã có đủ 1.603 ảnh nguồn, chạy `python -X utf8 tools/package_submission.py` để tạo [ZIP nộp bài](CV04_24122033_24122005_24122038_24122040.zip) ở thư mục gốc. Công cụ đặt báo cáo PDF ở ngoài cùng, kèm ba thư mục dữ liệu. Thư mục `docs/` trong ZIP chỉ có ba tài liệu Markdown đánh số 1–3 và bốn bảng Excel bàn giao. Công cụ đọc lại từng tệp trong ZIP và so sánh với bản trên đĩa.

- **Số lượng**: Mục tiêu 8.000 cặp toàn nhóm và 2.000 cặp mỗi người. Bản dữ liệu hiện có **9.728 dòng gồm tiêu đề** (`551` tiêu đề) và **9.177 dòng nội dung**. Bỏ dòng trùng còn **9.004 cặp hợp lệ duy nhất** (4/4 thành viên đạt ≥ 2.000 cặp). Số cặp theo người xem ở [`docs/SAN_LUONG_THANH_VIEN.xlsx`](docs/SAN_LUONG_THANH_VIEN.xlsx) và [`docs/LICH_SU_SUA_STT.xlsx`](docs/LICH_SU_SUA_STT.xlsx).
- **Chất lượng**: Khi đối soát, tính tỷ lệ trên các cặp đã kiểm tra hợp lệ. Theo đề, ngưỡng nghiệm thu là không quá 30%, mục tiêu nội bộ không quá 20%. Các lỗi phát hiện phải được sửa và rà trường hợp tương tự. Tỷ lệ cờ tự động và số dòng tiêu đề được báo trong sheet THONG_KE và qa_report.json.
- **Không chứa**: mật khẩu, token/API key (`kaggle.json`, `.env`), thư mục tạm (`.venv/`, `staging/`, `__pycache__/`).
- **Không đặt tên** kiểu `final`, `final2`, `final_new`.
- **Hạn nộp bản cuối** là 23h59 ngày 25/12/2026. ZIP gồm dữ liệu và một báo cáo dưới 5 trang. Tên ZIP theo mẫu `MãĐềTài_MSV1_MSV2_MSV3_MSV4.zip`, với MSSV nhóm trưởng đứng đầu rồi đến các thành viên theo thứ tự đăng ký. [Báo cáo PDF](docs/CV04_Report.pdf)
