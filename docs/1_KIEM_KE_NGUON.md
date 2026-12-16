# Kiểm Kê Nguồn Dữ Liệu Song Ngữ Hán – Việt (Nhóm CV04 — Bước 1 & 2)

Đối chiếu theo [`Hướng dẫn dóng hàng Hán-Việt.pdf`](H%C6%B0%E1%BB%9Bng%20d%E1%BA%ABn%20d%C3%B3ng%20h%C3%A0ng%20H%C3%A1n-Vi%E1%BB%87t.pdf) và phân công `CV04` (`raw_data/Thông tin dữ liệu.png`).

## 1. Bảng Kiểm Kê 3 Bộ Sách

| Trường | `CV04_VPO_01` (`VPO_01`) | `CV04_VPO_02` (`VPO_02`) | `CV04_VPO_03` (`VPO_03`) |
| :--- | :--- | :--- | :--- |
| **Tên tài liệu** | *Hán Văn Tinh Túy* (Lãng Nhân) | *Thể loại từ Việt Nam thời trung đại: Văn bản – Tác giả – Tác phẩm* (Phạm Văn Ánh) | *Thơ văn Lý–Trần*, Tập II, Quyển Thượng (Nguyễn Huệ Chi chủ biên) |
| **Tệp gốc (`raw_data/`)** | `Hán văn tinh tuý - Lãng Nhân.pdf` | `Thể loại từ VN thời trung đại - Phạm Văn Ánh.pdf` | `Thơ văn Lý-Trần tập 2 - Nguyễn Huệ Chi.pdf` |
| **Định dạng** | PDF Scan (`386` tr) | PDF Scan (`645` tr, text layer lỗi chữ Hán) | PDF Scan (`965` tr) |
| **Phạm vi hợp lệ** | Sách `1..375` (`PDF 7..381`, **375 trang**, gồm trang chẵn Hán–âm–nghĩa và trang lẻ tiêu đề hoặc dịch thơ) | Từ đầu Phần Ba đến ba trang đầu Phụ lục 2 (sách 127–540, PDF 134–547), **414 trang OCR**. Bỏ các trang 378–380 thiếu nguyên văn và 545–547 là bảng Phụ lục 2, còn **408 trang đầu vào dóng hàng**. | Sách 19–863 (PDF 17–861), **811 trang OCR** (đã bổ sung `688–703` ở Batch A) và **787 trang đầu vào dóng hàng**. Xem loại trừ ở mục 2. |
| **Công thức lệch trang** | `pdf_page = book_page + 6` | `pdf_page = book_page + 7` *(sách `1..593`)* | `book_page = pdf_page + 2` *(từ `PDF 7`)* |
| **Ghi chú xử lý** | Bài *Thạch Hào lại* (`PDF 100`) và *Thu dạ hoài ngâm* (`PDF 367..381`) để trống cột Dịch nghĩa | Phần Một, Phần Hai (PDF 8–133) và các trang PDF 548–645 nằm ngoài phạm vi OCR. Phụ lục 3 (PDF 552–604) gồm ảnh nguyên bản chữ Hán và được dùng để kiểm kê. [Các bài khuyết và nguồn ảnh](2_THONG_KE_BO_SUNG.md) | Bổ sung bản dịch nghĩa bài 3 (*Thiền tông chỉ nam tự*) bù trang 25 trắng từ tệp của chị Lưu Như |

## 2. Kiểm kê các trang loại trừ theo PDF gốc (Việc 2)

| Cuốn | Dải PDF loại | Trang sách | Nội dung xác minh trực tiếp trên ảnh PDF | Kết luận |
| :--- | :--- | :--- | :--- | :--- |
| `VPO_02` | `378–379` | `371–372` | Phạm Thái — *Sơ kính tân trang* (thuần Chữ Nôm, không có nguyên văn chữ Hán) | Loại hợp lệ |
| `VPO_02` | `380` | `373` | Nửa trên: Phạm Thái (Chữ Nôm); nửa dưới: tiểu sử Hồ Xuân Hương + tiêu đề & 2 câu đầu chữ Hán bài *Thuật ý kiêm giản hữu nhân Mai Sơn Phủ* (`花飄飄，木蕭蕭，`) | Đã khôi phục phần mở đầu bài Hồ Xuân Hương qua `config/realign_review.json` |
| `VPO_02` | `545–547` | `538–540` | Phụ lục 2: bảng danh mục sách & điệu từ (không phải văn bản song ngữ) | Loại hợp lệ |
| `VPO_03` | `25` | `27` | Trang trắng bản in; đã bổ sung bản dịch nghĩa Bài 3 (*Thiền tông chỉ nam tự*) | Đã bù |
| `VPO_03` | `323–324` | `325–326` | Thuần `CHÚ THÍCH` `(3)–(28)` (không có nguyên văn chính văn mới) | Loại hợp lệ |
| `VPO_03` | `493–495` | `495–497` | Cuối bài *Thầy trò hỏi đáp* (đã dùng ảnh gốc khôi phục đoạn cuối); nửa dưới `495` bắt đầu Bài 205 *Cư trần lạc đạo phú* | Đã khôi phục phần hỏi đáp |
| `VPO_03` | `496–525` | `498–527` | Bài 205 *Cư trần lạc đạo phú* (thuần Chữ Nôm, không phải Hán văn) | Loại hợp lệ |
| `VPO_03` | `526–535` | `528–537` | Thuần `CHÚ THÍCH` cho *Cư trần lạc đạo phú* | Loại hợp lệ |
| `VPO_03` | `688–703` | `690–705` | **Thơ Hán–Việt thuần túy** từ Bài 268 (*Mai hoa*) qua Bài 275 (*Tặng sĩ đồ tử đệ*) đến cuối Bài 284 (đủ Hán, Phiên âm, Dịch nghĩa, Dịch thơ), bị bỏ sót nhầm ở vòng 1 | **Đã khôi phục (Batch A — 16 trang, 89 dòng sạch)** |
| `VPO_03` | `704–714` | `706–716` | Bài 285 *Vịnh Vân Yên tự phú* (thuần Chữ Nôm) + `CHÚ THÍCH` | Loại hợp lệ |
| `VPO_03` | `716` | `718` | Phần nối tiếp *Vịnh Vân Yên tự phú* / chú thích Chữ Nôm (không có Hán văn mới) | Loại hợp lệ |

Khoảng PDF 17–861 của `VPO_03` có 845 trang. Sau khi bổ sung Batch A (`688–703`, 16 trang), số trang loại trừ do trang trắng / Chữ Nôm (`25`, `493–525`, `716` — riêng `493–495` đã chép bổ sung từ ảnh gốc) là 34 trang, còn **811 trang OCR** và **787 trang đầu vào dóng hàng** (sau khi loại thêm các trang thuần chú thích / Nôm `323–324`, `526–535`, `704–714`). Dải `688–703` đã được đưa vào phân công `kin` (`648–861`) và xuất đầy đủ trong `VPO_03_parallel.tsv`.

[Cấu hình phạm vi](../config/book_manifest.json) · [README VPO_03](../CV04_VPO_03/README.md)

## 3. Quy chuẩn đầu ra
- **Cấu trúc 4 cột**: `Hán` – `Dịch âm` – `Dịch nghĩa` – `Dịch thơ`, có dòng tiêu đề riêng trước mỗi bài; cột khuyết để `""`.
- **Chữ mờ/khuyết**: Chuẩn hóa ký hiệu chữ khuyết thành `[MASK]`.
- **Đối soát lại với bản in.** Hiệu đính theo cụm Hán–Việt có số trang nguồn. Mỗi cụm giữ cùng phạm vi nội dung giữa các vế và có thể tách hoặc ghép lại theo câu thực tế. Các cụm hiệu đính được ghi theo số dòng TSV sau khi xuất.
- **Cấu trúc mỗi thư mục `CV04_VPO_01..03/`**: `01_nguon/` (ảnh nguồn), `02_ocr_tho/{han,viet}/` (JSON OCR thô), `03_text_sach/{han,phien_am,dich_nghia,dich_tho}.txt` (UTF-8 NFC, tách riêng từng lớp), `04_dong_hang/<MA>_parallel.{tsv,xlsx}` + `<MA>_provenance.tsv` + `qa_report.json` + `word_coverage_report.json`, và `README.md`.
