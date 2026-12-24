# VPO_03 Thơ văn Lý–Trần, Tập II, Quyển Thượng

## 1. Kiểm kê nguồn

- **Ấn bản và tệp nguồn.** *Thơ văn Lý–Trần*, Tập II, Quyển Thượng, do Nguyễn Huệ Chi chủ biên. Tài liệu môn học cấp là bản PDF scan 965 trang, tên tệp “Thơ văn Lý-Trần tập 2 - Nguyễn Huệ Chi.pdf”.
- **Ánh xạ và phạm vi.** Từ PDF 7, số trang sách = số trang PDF + 2. Khoảng xét là trang sách 19–863 (PDF 17–861), có 845 trang. Sau khi khôi phục đủ dải Batch A (`PDF 688–703`, 16 trang thơ Hán–Việt) và trừ 34 trang trắng / Chữ Nôm (`25`, `493–525`, `716` — riêng `493–495` đã chép bổ sung từ ảnh gốc), còn **811 trang OCR** và **787 trang đầu vào dóng hàng** (sau khi loại các trang thuần chú thích / Nôm `323–324`, `526–535`, `704–714`). Bài *Phiến minh* ở PDF 861 vẫn được giữ.
- **Nguồn bổ sung & ngoại lệ bản in.** PDF 25 (trang sách 27) bị trắng nên không có bản in Dịch âm cho phần giữa *Thiền tông chỉ nam tự* (`L89–L149`); nhóm bổ sung phần Dịch nghĩa từ nguồn đối chiếu của nhóm (`bai_03_thien_tong_chi_nam_tu_dich_nghia.txt`) và giữ cột `Dịch âm` trống ở `L89–L149` theo nguyên tắc bảo toàn nguyên bản (Guideline 4.1).

| Trang PDF | Giai đoạn / Trạng thái | Nội dung |
| --- | --- | --- |
| 1–16 | Ngoài phạm vi | Bìa, lời giới thiệu, phàm lệ và tiểu dẫn đầu tập |
| 25 | Chọn trang OCR | Trang scan trắng; bổ sung Dịch nghĩa từ tệp riêng, giữ trống Dịch âm `L89–L149` |
| 493–525 | Chọn trang OCR / Khôi phục | PDF 493–495 đã chép bổ sung cuối bài *Thầy trò hỏi đáp*; PDF 496–525 là *Cư trần lạc đạo phú* và *Đắc thú lâm tuyền thành đạo ca* (Chữ Nôm) |
| 688–703 | Đã khôi phục (Batch A) | 16 trang thơ Hán–Việt thuần túy (Bài 268 *Mai hoa* đến hết Bài 284, `89` dòng sạch gồm tiêu đề) |
| 323–324, 526–535, 704–714, 716 | Loại trừ hợp lệ | Trang thuần khảo đính/chú thích hoặc Chữ Nôm *Vịnh Vân-yên tự phú* và *Tức cảnh* (bài 286, PDF 716) |
| 862–965 | Ngoài phạm vi | *Giáo tử phú* (Chữ Nôm), khảo đính, sách dẫn và mục lục cuối sách |

### Các bài chép bổ sung

Sau *Phiến minh*, dòng 6058–6126 gồm 11 bài khôi phục từ ảnh theo thứ tự trang PDF. Có 58 dòng nội dung, trong đó 48 dòng thơ có đủ bốn lớp và 10 dòng văn xuôi của bài 343 không có dịch thơ. Cột `page_han` và `page_viet` của bảng truy vết ghi trang nguồn của từng dòng. Riêng bài *Mai*, nghĩa ở PDF 460 và thơ ở PDF 461. Xem danh sách trong [kiểm kê nguồn](../docs/1_KIEM_KE_NGUON_VA_PHAN_CONG.md).

Dòng 6127–6293 gồm bảy bài tìm thấy khi so bảng với mục lục in, có 160 dòng nội dung.

| Bài in | Tác phẩm | PDF | Dòng TSV |
| ---: | --- | ---: | ---: |
| 67 | *Điệu tiên sư* | 228–229 | 6127–6131 |
| 68 | *Thị chúng* | 229–230 | 6132–6136 |
| 72 | *Xuất trần* | 233 | 6137–6141 |
| 74 | *Tâm vương* | 235 | 6142–6146 |
| 109 | *Trừu thần ngâm* | 290–292 | 6147–6175 |
| 207 | *Thượng sĩ hành trạng* | 536–545 | 6176–6284 |
| 330 | *Bạch-đằng giang* | 795–796 | 6285–6293 |

*Thượng sĩ hành trạng* là văn xuôi có xen kệ. Sách không có mục dịch thơ cho bài này, nên bản dịch các câu kệ nằm ở cột Dịch nghĩa.

## 2. Thống kê và tự kiểm tra (Sau đợt đối chiếu cuối)

| Chỉ số | Số lượng |
| --- | ---: |
| Cặp nội dung, không tính tiêu đề | **5.946** |
| Cặp hợp lệ sau khi loại trùng | 5.776 |
| Dòng tiêu đề bài | 347 |
| Tổng dòng trong TSV và dữ liệu Excel | 6.293 |
| Số dòng trong mỗi tệp `03_text_sach/*.txt` (gồm tiêu đề) | 6.293 |
| Cặp nội dung có dịch nghĩa hoặc dịch thơ | 5.946 |
| Dòng nội dung có cờ QA tự động | 25/5.946 (0,42%) |

Bảng TSV và sheet `DONG_HANG` trong Excel khớp từng ô. Bốn tệp văn bản sạch (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`) ở chuẩn UTF-8 NFC khớp từng dòng với 4 cột của TSV. Tệp `qa_report.json` ghi **0 dòng thiếu vế, 0 lỗi định dạng và 0 cờ sót ký hiệu chú thích**. Tính cả tiêu đề, có 28/6.293 (0,44%) dòng kích hoạt cờ QA tự động.

## 3. Phương pháp dóng hàng

### 3.1. Công cụ, mô hình và dữ liệu

- **PyMuPDF** xuất PNG 300 DPI; **OpenCV / Pillow** tách vùng đọc hai cột và dòng chú thích; **PaddleOCR** (`chinese_cht`) và **VietOCR** (`vgg_transformer`) lưu JSON OCR vào `02_ocr_tho/`.
- **Đầu ra.** Bảng TSV/XLSX 4 cột (`Hán`, `Dịch âm`, `Dịch nghĩa`, `Dịch thơ`, sheet `DONG_HANG` + `THONG_KE`), 4 tệp `03_text_sach/*.txt` UTF-8 NFC (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`), và tệp truy vết `VPO_03_provenance.tsv`.

### 3.2. Dóng hàng và đối soát 4 vòng

1. Phân đoạn tác phẩm theo mốc mục lục, tiêu đề và tọa độ hai cột; dóng thơ/kệ theo dòng và văn xuôi theo ranh câu bản dịch nghĩa.
2. **Vòng 2 (`realign_review.json`)**: Khôi phục Batch A (`688–703`), Batch B1 (14 cụm / 295 hàng *Thơ Tuệ Trung*, *Tuệ Trung ngữ lục*, *Lê Văn Hưu sử luận*), Batch B2 và cụm hiệu đính trọng điểm *Văn bia Trường Tân* (`PDF 640–642`).
3. **Vòng 3 (`polish_review.json`)**: Rà thêm **103 cụm** (xử lý dứt điểm các đoạn gộp/dồn câu ở `L3059–3086`, `L3365–3385`, `L5096–5131`, *Niệm Phật luận*, *Sám hối tị căn tội*, *Dĩ Lý đức giám Lê luận*, *Quá Bành-trạch phỏng Đào Tiềm cựu cư*, toàn bộ 16 cụm Hán vỡ/rớt chữ đối chiếu ảnh gốc, loại chú thích lọt nhầm, chuẩn hóa ký tự khuyết bia đá sang `[MASK]` ở `PDF 624–638`).
4. **Vòng 4 (`ocr_corrections.json`)**: Hiệu đính thêm **8.824 bản sửa** trên cả 4 cột theo ảnh scan gốc (sửa chữ Hán nhầm nét/giản thể → phồn thể, sai dấu thanh/âm tiết và xóa số chú thích thừa). `detect_drift.py` đạt **0/0/0/0** (`phonetic_drift_runs_ge3 = 0`, `type_b_leakages = 0`, `type_c_dumps = 0`, `page_boundary_issues = 0`), cờ lệch Hán–âm giảm từ `88` xuống còn **`0`**.

## 4. Cấu trúc thư mục

```text
CV04_VPO_03/
├── 01_nguon/
│   ├── *.png
│   └── bai_03_thien_tong_chi_nam_tu_dich_nghia.txt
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
│   ├── VPO_03_parallel.tsv
│   ├── VPO_03_parallel.xlsx
│   ├── VPO_03_provenance.tsv
│   ├── qa_report.json
│   └── word_coverage_report.json
└── README.md
```

## 5. Tái lập và đối chiếu từ dữ liệu

1. **Từ ảnh nguồn.** Dùng bản scan nêu ở mục 1, xuất PNG 300 DPI và chạy PaddleOCR `chinese_cht` + VietOCR `vgg_transformer` vào `02_ocr_tho/`.
2. **Dóng và hiệu đính.** Chạy `python3 main.py align --book VPO_03` để tái tạo toàn bộ đầu ra từ `02_ocr_tho/`, `bai_03_thien_tong_chi_nam_tu_dich_nghia.txt` và `config/`.
3. **Đối chiếu đầu ra.** Chạy `python3 main.py validate` và `python3 tools/detect_drift.py`, đối chiếu TSV với Excel `DONG_HANG` và 4 tệp `03_text_sach/*.txt`.

Ở đợt trước, nhóm đã đối chiếu 84 dải theo ảnh gốc. Xem [Ghi chú bản in](../docs/GHI_CHU_BAN_IN.xlsx) và [Lịch sử sửa theo dòng](../docs/LICH_SU_SUA_STT.xlsx).

## Đối chiếu ngày 23/12

Bảng rà có 53 dải, gồm 118 dòng tính cả ngữ cảnh. Đoạn chính văn từ PDF 29–32 ở dòng 183–187. Bốn câu thơ cuối bài Tặng Nghĩa Xuyên công II nằm trên PDF 587, dòng 4230–4233. Ba cụm sau hiệu đính ô xử lý ranh 1541–1542, gộp câu đảo thứ tự ở 5517 và tách hai câu Giang trung dạ cảnh ở 5818–5819.

## Bổ sung bản dịch thơ thứ hai ngày 25/12

Mười bốn bài in hai bản dịch thơ nhưng bảng trước chỉ có một. Bản thứ hai nay nằm cùng ô Dịch thơ, sau dấu ` / `. Dưới đây là số bài in: 44, 161, 180, 226, 249, 250, 261, 263, 267, 294, 316, 327, 353 và 360. Dải dòng, trang PDF và người dịch có trong [Lịch sử sửa theo dòng](../docs/LICH_SU_SUA_STT.xlsx), mã R9.

Nhóm cũng khôi phục chữ 焉 ở dòng 5761 và sửa chữ hoặc dấu câu ở các dòng 1552, 3551, 3873, 4168, 4606, 5500 và 5749. Chữ in “Giơ chết” ở PDF 190 và “nối đen” ở PDF 687 được giữ theo sách.
