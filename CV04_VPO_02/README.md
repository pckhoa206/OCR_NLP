# VPO_02 Thể loại từ Việt Nam thời trung đại

## 1. Kiểm kê nguồn

- **Ấn bản và tệp nguồn.** *Thể loại từ Việt Nam thời trung đại: Văn bản – Tác giả – Tác phẩm* của Phạm Văn Ánh, Nhà xuất bản Đại học Sư phạm (ISBN 978-604-54-4598-3). Tài liệu môn học cấp là bản PDF scan 645 trang, tên tệp “Thể loại từ VN thời trung đại - Phạm Văn Ánh.pdf”. Lớp chữ của PDF nhận sai chữ Hán nên nhóm nhận dạng từ ảnh.
- **Ánh xạ và phạm vi.** Trong các khoảng trang in được kiểm kê bên dưới, số trang PDF = số trang sách + 7. OCR **414 trang** từ đầu Phần Ba đến ba trang đầu Phụ lục 2, tương ứng trang sách 127–540 (PDF 134–547). Dóng hàng **408 trang** sau khi bỏ PDF 378–380 (bốn bài thiếu nguyên văn) và PDF 545–547 (ba trang đầu bảng tra cứu ở Phụ lục 2).
- **Ngoài phạm vi OCR.** PDF 1–7 là phần đầu sách (bìa, mục lục và lời nói đầu). PDF 8–133 là hai phần chuyên khảo. PDF 548–551 là phần tiếp theo của Phụ lục 2, PDF 552–604 là Phụ lục 3 và PDF 605–645 gồm tài liệu tham khảo cùng các trang cuối sách.

### 1.1. Bài từ khuyết nguyên văn & ngoại lệ bản in

Bốn bài từ Nôm của **Phạm Thái**, trích *Sơ kính tân trang* (`A.1390` / `AB.275`), chỉ in phiên âm Quốc ngữ nên nằm ngoài bảng dóng hàng (riêng đoạn mở đầu bài *Thuật ý kiêm giản hữu nhân Mai Sơn Phủ* ở cuối PDF 380–381 đã được khôi phục đầy đủ).

| Điệu từ và câu mở đầu | Trang sách / PDF |
| --- | --- |
| *Tây giang nguyệt* — “Oanh yến véo von gọi khách…” | 371 / 378 |
| *Tây giang nguyệt* — “Im ỉm màn sương đợi khách…” | 372 / 379 |
| *Nhất tiễn mai* — “Tuyết sương lác đác nguyệt mờ mờ…” | 372 / 379 |
| *Nhất tiễn mai* — “Trăng soi vằng vặc vóc non mờ…” | 372–373 / 379–380 |

Ba bài khuyết một phần chữ Hán trong bản in được giữ đúng nguyên bản. Các dòng Dịch âm, Dịch nghĩa và Dịch thơ nằm ở đầu trang, từng bị rớt khi bài thơ vắt qua hai trang, đã được khôi phục theo ảnh scan ở Vòng 4:

| Tác giả và bài | Trang sách / PDF | Phần khuyết theo bản in |
| --- | --- | --- |
| Lý Đạo Tái (Huyền Quang), *Tây giang nguyệt* | 131–133 / 138–140 | Khuyết hạ phiến, bốn câu sau được đánh dấu `[...]` trong nguồn |
| Nguyễn Huy Oánh, *Toại sơ hành trạng* (*Quế chi hương*) | 214–218 / 221–225 | Khuyết một chữ ở câu cuối, ghi `霸橋[MASK]詩` |
| Phạm Nguyễn Du, *Hành hương tử* | 296–297 / 303–304 | Khuyết hạ phiến (tám câu sau) do mất tờ 30 |

Ở dòng 13, câu “Chim ba chân đậu trên mũ.” trên PDF 140 kết thúc phần còn lại của thượng phiến. Dòng 306 đã có đủ hai vế mặt trời và mặt trăng trên PDF 192. Bài *Tam Điệp sơn* giữ đúng hai lần lặp ở dòng 1269–1270 theo PDF 366–368.

### 1.2. Ảnh nguyên bản chữ Hán trong Phụ lục 3 của sách

Phụ lục 3 mang tên *Ảnh chụp một số văn bản từ Việt Nam (Nguyên bản chữ Hán)*, ở trang sách 545–596 (PDF 552–604), dùng để đối chiếu khi kiểm kê.

## 2. Thống kê và tự kiểm tra (Sau đợt đối chiếu cuối)

| Chỉ số | Số lượng |
| --- | ---: |
| Cặp nội dung, không tính tiêu đề | **2.079** |
| Cặp hợp lệ sau khi loại trùng | 2.076 |
| Dòng tiêu đề bài | 179 |
| Tổng dòng trong TSV và dữ liệu Excel | 2.258 |
| Số dòng trong mỗi tệp `03_text_sach/*.txt` (gồm tiêu đề) | 2.258 |
| Cặp nội dung có dịch nghĩa hoặc dịch thơ | 2.079 |
| Dòng nội dung có cờ QA tự động | 4/2.079 (0,19%) |

Bảng TSV và sheet `DONG_HANG` trong Excel khớp từng ô. Bốn tệp văn bản sạch (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`) ở chuẩn UTF-8 NFC khớp từng dòng với 4 cột của TSV. Tệp `qa_report.json` ghi **0 dòng thiếu vế, 0 lỗi định dạng và 0 cờ sót ký hiệu chú thích**. Tính cả tiêu đề, có 4/2.258 (0,18%) dòng kích hoạt cờ QA tự động (đã bổ sung 1.583 bản sửa OCR Vòng 4 theo ảnh scan trong `config/ocr_corrections.json`).

## 3. Phương pháp dóng hàng

### 3.1. Công cụ, mô hình và dữ liệu

**Đầu vào.** Ảnh từ bản PDF scan và JSON OCR có văn bản, tọa độ hộp chữ theo từng trang.

- **PyMuPDF** xuất ảnh PNG ở 300 DPI theo số trang PDF. **OpenCV và Pillow** hỗ trợ xử lý ảnh và vùng đọc.
- **PaddleOCR** (`chinese_cht`) đọc chữ Hán phồn thể. **VietOCR** (`vgg_transformer`) đọc dịch âm Quốc ngữ, dịch nghĩa và dịch theo nguyên điệu.
- **Python** làm sạch, tách tác phẩm, dóng hàng và xuất dữ liệu đồng bộ.

**Đầu ra.** Bảng kết quả 4 cột (`Hán`, `Dịch âm`, `Dịch nghĩa`, `Dịch thơ`) với dòng tiêu đề đặt trước từng bài; `03_text_sach/` tách riêng 4 tệp UTF-8 NFC (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`) và `VPO_02_provenance.tsv` truy vết trang/thành viên từng dòng.

### 3.2. Cách dóng và kiểm chứng 3 vòng

1. Bỏ vùng đầu trang và dò đường kẻ chú thích để giới hạn vùng đọc OCR; gom khối xuyên trang theo tác phẩm và tách bài nhỏ trong chùm theo tiêu đề.
2. Qua 3 vòng hiệu đính bản in (`print_review.json`, `realign_review.json`, `polish_review.json`), đã áp dụng **232 cụm** (gồm Vòng 3 bổ sung **87 cụm** khôi phục các dòng đầu/cuối trang bị cắt lề trên PDF và tách/dóng lại *Lời tự tựa Cổ Duệ từ*, *Ngự chế từ*, *Vọng Giang Nam*, *Triều trung thố*). Bộ kiểm tra `detect_drift.py` đạt **0/0/0/0** (`phonetic_drift_runs_ge3 = 0`, `type_b_leakages = 0`, `type_c_dumps = 0`, `page_boundary_issues = 0`).

## 4. Cấu trúc thư mục

```text
CV04_VPO_02/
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
│   ├── VPO_02_parallel.tsv
│   ├── VPO_02_parallel.xlsx
│   ├── VPO_02_provenance.tsv
│   ├── qa_report.json
│   └── word_coverage_report.json
└── README.md
```

## 5. Tái lập và đối chiếu từ dữ liệu

1. **Từ ảnh nguồn.** Giữ số trang PDF khi xuất PNG 300 DPI, nhận dạng PaddleOCR `chinese_cht` và VietOCR `vgg_transformer` vào `02_ocr_tho/`.
2. **Dóng và hiệu đính.** Chạy `python3 main.py align --book VPO_02` từ JSON OCR đã lưu.
3. **Đối chiếu đầu ra.** Chạy `python3 main.py validate` và `python3 tools/detect_drift.py`, kiểm tra khớp từng dòng giữa TSV, Excel sheet `DONG_HANG` và 4 tệp `03_text_sach/*.txt`.

Ở đợt trước, nhóm đã đối chiếu 23 dải theo ảnh gốc. Xem [Ghi chú bản in](../docs/GHI_CHU_BAN_IN.xlsx) và [Lịch sử sửa theo dòng](../docs/LICH_SU_SUA_STT.xlsx).

## Đối chiếu ngày 23/12

Đã đối chiếu 16 dải với 28 dòng gồm cả ngữ cảnh. PDF 197–201 phân biệt 惱 và 催 ở 341–342, thơ “Buồn” rồi “Giục”. Phần nghĩa ở cuối 2117 nối qua PDF 529–530. Câu về phong vận và toán số bắt đầu ở 2118.

## Bổ sung ngày 25/12

Dòng 2255–2258 là bài từ thứ nhất trên biển gỗ ở nhà thờ họ Nguyễn Huy, PDF 409–410. Bài gồm bốn câu, có Hán, dịch âm và dịch nghĩa. Sách không in nhan đề riêng và không có dịch thơ, nên bảng không có dòng tiêu đề và để trống cột Dịch thơ. Bài đặt ở cuối bảng để số dòng cũ không đổi.

Tám dòng 257, 343, 641, 764, 766, 768, 1854 và 1982 được sửa chữ hoặc dấu câu theo ảnh. Ví dụ, dòng 343 in “ý mã tâm viên” và dòng 768 in “Cao đường vui thoả tôn nhan.”.
