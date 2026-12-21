# Tổng Hợp Quá Trình Sửa Bài Và Phương Pháp Thực Hiện (Nhóm CV04)

Tài liệu này tổng hợp toàn bộ các hạng mục nhóm **CV04** (`24122033` Trần Trung Hiếu, `24122005` Lê Gia Khánh, `24122038` Phạm Chấn Khoa, `24122040` Cái Hoàng Bảo Kin) đã khắc phục kể từ khi nhận phản hồi trong *Hồ sơ sửa bài* (15/12/2026), cùng phương pháp, công cụ và kết quả kiểm chứng trước khi nộp lại.

---

## 1. Đối chiếu hoàn thành theo *Hồ sơ sửa bài* (15/12/2026)

| Hạng mục trong Hồ sơ sửa bài | Thực trạng bản nộp cũ (30/11) | Những gì nhóm đã sửa (Vòng 2 → Vòng 4) | Minh chứng đối chiếu |
| :--- | :--- | :--- | :--- |
| **Gửi mẫu 48 giờ đầu** (`VPO_03 STT 7242–7253`) | Ghép Hán *Văn bia Trường Tân* với Việt tiểu sử Pháp Loa (`PDF 640–642`). | Đã đối chiếu ảnh gốc `0640–0642.png`, bỏ sạch tiểu sử Pháp Loa, dóng lại trọn bài `25` dòng (`1` tiêu đề + `24` câu, nay `L4612–L4632`). Đã gửi mẫu và được trợ giảng xác nhận đạt; đổi `phien_am.txt` → `dich_am.txt` cho bản đầy đủ. | `CV04_VPO_03/04_dong_hang/VPO_03_parallel.tsv` (`L4612–L4632`), `GHI_CHU_BAN_IN.xlsx` |
| **Việc 1 · Dóng hàng** (`3.649` hàng sai ghép/ranh, `46,21%`) | Sai ghép/ranh diện rộng ở `VPO_03`, `VPO_02`, `VPO_01`; nhiều đoạn dồn nhiều câu Việt vào 1 hàng (`STT 6254–6261`). | Dóng lại **100% (`3.649/3.649` hàng)** qua `451` cụm trong `config/realign_review.json` (gồm Batch B1: `14` cụm / `295` hàng Hán hỏng và Batch B2, còn **`0` cụm chờ**). Tách toàn bộ ca dồn đoạn (`STT 6254–6261` và các đoạn tương tự) về từng đơn vị câu trọn ý (`type_c_dumps = 0`, `type_b_leakages = 0`). | `LICH_SU_SUA_STT.xlsx`, `DOI_CHIEU_TUNG_DONG.xlsx`, `4_KIEM_TOAN_LECH_HANG.md` |
| **Việc 2 · Độ phủ nguồn & ranh trang** | `VPO_02` dính tiêu đề vào thân, trượt cột ở ranh trang; `VPO_03` bỏ sót 16 trang thơ Hán–Việt (`PDF 688–703`). | Khôi phục đủ **Batch A** (`VPO_03 PDF 688–703`, `16` trang / `89` dòng sạch) và `PDF 493–495`; rà sạch lỗi ranh trang `VPO_02` (`page_boundary_issues = 0`), khôi phục nửa dưới `PDF 380` (*Thuật ý kiêm giản hữu nhân Mai Sơn Phủ*). Giữ nguyên câu chữ bản in, mọi khác biệt bản in ghi vào `GHI_CHU_BAN_IN.xlsx`. | `1_KIEM_KE_NGUON.md`, `GHI_CHU_BAN_IN.xlsx`, `CV04_VPO_01..03/01_nguon/` (`1.603` PNG 300 DPI) |
| **Việc 3 · Thư mục, tệp sạch & thống kê theo người** | Gộp các lớp tiếng Việt vào 1 file `viet.txt`; chưa tách sản lượng theo từng thành viên. | Xóa `viet.txt` và `phien_am.txt`; tách đúng **4 tệp UTF-8 NFC** (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`) khớp **100% từng dòng và từng ký tự** với `.tsv`/`.xlsx`. Xuất `VPO_0x_provenance.tsv` truy vết trang + thành viên; **4/4 thành viên đạt ≥ 2.000 cặp hợp lệ duy nhất** (`8.805` cặp). | `CV04_VPO_01..03/03_text_sach/`, `SAN_LUONG_THANH_VIEN.xlsx`, `3_PHAN_CONG_4_NGUOI.md` |
| **Hồ sơ nộp lại & Kiểm toán chất lượng** | Chưa có bảng ánh xạ STT cũ→mới, bảng đối chiếu phản hồi, bảng ghi chú bản in và kiểm toán soi ảnh độc lập. | Xuất đủ 4 bảng chuẩn hóa (`LICH_SU_SUA_STT.xlsx`, `DOI_CHIEU_TUNG_DONG.xlsx`, `SAN_LUONG_THANH_VIEN.xlsx`, `GHI_CHU_BAN_IN.xlsx`), báo cáo 4 trang `CV04_Report.pdf`, kiểm toán drift (`4_KIEM_TOAN_LECH_HANG.md`) và kiểm toán soi ảnh ngẫu nhiên Vòng 4 (`5_KIEM_TOAN_CHAT_LUONG.md`). | `docs/CV04_Report.pdf`, `docs/*.xlsx`, `docs/1..6_*.md` |

---

## 2. Chi tiết các đợt sửa lớn (Vòng 2, Vòng 3 và Vòng 4)

### 2.1. Vòng 2 — Dóng lại toàn bộ `3.649/3.649` hàng sai ghép/ranh & khôi phục nguồn (`config/realign_review.json`)
- **Phạm vi**: `451` cụm hiệu đính (`VPO_01`: `73`, `VPO_02`: `125`, `VPO_03`: `253`), phủ toàn bộ `3.649/3.649` dòng bị gắn cờ *Sai ghép/ranh* trong bảng phản hồi 8.530 dòng (`0` dòng tồn đọng).
- **Khôi phục Batch A (`VPO_03 PDF 688–703`)**: Bổ sung OCR và dóng mới `16` trang thơ Hán–Việt thuần túy (Bài 268 *Mai hoa* đến hết Bài 284, `89` dòng sạch) cùng `16` ảnh 300 DPI tương ứng trong `CV04_VPO_03/01_nguon/`.
- **Hoàn tất Batch B1 & B2 (các khối Hán vỡ nặng)**: Chép lại từ ảnh scan gốc `14` cụm / `295` hàng thuộc *Thơ Tuệ Trung*, *Tuệ Trung ngữ lục*, *Lê Văn Hưu sử luận*, *Đáp quốc vương tặc thế chi vấn* & *Lâm chung di chúc* (`PDF 393–396`), cùng cụm mẫu *Văn bia Trường Tân* (`PDF 640–642`).
- **Tách tệp sạch & truy vết sản lượng**: Cân bằng lại ranh giới phân công `VPO_03` trong `config/member_splits.json`, bổ sung `src/provenance.py` xuất `VPO_0x_provenance.tsv` cho từng dòng để chứng minh 4/4 thành viên đạt ≥ `2.000` cặp hợp lệ duy nhất (không tính `533` dòng tiêu đề và dòng trùng lặp).

### 2.2. Vòng 3 — Quét sạch toàn cục, đổi `phien_am.txt → dich_am.txt` & xử lý 100% Hán vỡ (`config/polish_review.json`)
- **Phạm vi**: `196` cụm hiệu đính bổ sung (`VPO_01`: `14`, `VPO_02`: `87`, `VPO_03`: `95`) đối chiếu trực tiếp ảnh scan cho toàn bộ các cụm nằm ngoài bảng phản hồi Vòng 1 nhưng có chênh lệch Hán–Dịch âm > `40%`, tỷ lệ độ dài Việt/Hán cực đoan, khuyết Dịch âm hoặc rớt chữ Hán.
- **Đổi tên & đồng bộ 4 lớp văn bản sạch**: Đổi `phien_am.txt` thành `dich_am.txt` trên toàn bộ 3 thư mục `03_text_sach/`, cập nhật `src/corpus_pipeline.py` (thêm `.strip()` khi xuất `.txt` để khớp từng ký tự với `.tsv`), `src/pipeline_runner.py` và `tests/test_suite.py`.
- **Xử lý dứt điểm toàn bộ 17 ca Hán vỡ/rớt chữ** (`Bài 202`, `212`, `222`, `231`, `241`, `243`, `245`, `247`, `258`, `316`, `319`, `327–328`, `339`, `341`, `348`, `353` ở `VPO_03`) và 4 ca lỗi thực chất cuối cùng của mẫu kiểm toán 400 dòng, khôi phục thêm `+4` câu thơ bị thiếu, đưa số dòng Hán vỡ về **`0`** (chỉ còn 2 câu gốc thật sự có 2 chữ trong sách in là `識得，` và `拈香。`).

### 2.3. Vòng 4 — Hiệu đính OCR diện rộng theo ảnh scan gốc (`config/ocr_corrections.json`)
- **Phạm vi**: Bổ sung **`4.650` ô hiệu đính** (`VPO_01`: `768`, `VPO_02`: `367`, `VPO_03`: `3.515`) được áp dụng tự động qua `apply_cell_corrections` trong `src/corpus_pipeline.py` ở bước cuối của `main.py align`.
- **Nội dung sửa**:
  - Sửa lỗi OCR chữ Hán nhầm nét, chuẩn hóa chữ giản thể về phồn thể đúng bản in gốc.
  - Sửa lỗi sai dấu thanh, sai âm tiết ở cột `Dịch âm` và xóa số thứ tự chú thích thừa lọt vào cuối câu (như `1*`, `2a`, `19`, ...).
  - Khắc phục triệt để các lỗi tiêu đề/trượt cột/cụt nghĩa còn sót khi rà soát cuối (`VPO_02 L709`, `L727–728`, `L1295–1296`, `L1303`, `L1925`; `VPO_03 L583`, `L4096`, `L4350`, `L5557`, `L5819`).
  - **Bảo toàn nguyên bản**: Không tự ý sửa lỗi in gốc hay cách dùng từ/dị thể vốn có trong sách in; mọi điểm khác biệt giữa các lớp bản in được ghi nhận rõ trong `GHI_CHU_BAN_IN.xlsx`.

---

## 3. Phương pháp và quy trình kỹ thuật sử dụng để sửa

1. **Nguyên tắc cấu hình hóa & tái lập 100% (Deterministic Patching)**:
   - Tuyệt đối không sửa tay trực tiếp lên file `.tsv`/`.xlsx` rời rạc (tránh mất đồng bộ hoặc không tái lập được).
   - Toàn bộ hiệu đính được lưu thành 4 tầng cấu hình có kiểm tra neo (anchor-verified):
     - Tầng 1: `config/print_review.json` (`64` cụm Vòng 1).
     - Tầng 2: `config/realign_review.json` (`451` cụm Vòng 2 — khớp chuỗi `expected_han` duy nhất và tự động cập nhật lại chỉ số tiêu đề).
     - Tầng 3: `config/polish_review.json` (`196` cụm Vòng 3 — quét sạch lỗi ranh giới, Hán vỡ, tiêu đề).
     - Tầng 4: `config/ocr_corrections.json` (`4.650` ô Vòng 4 — kiểm tra khớp chính xác cả 3 khóa `(stt, col, old)` trước khi thay `new`, đảm bảo không bao giờ sửa nhầm dòng nếu dữ liệu dịch chuyển).
   - Chạy lại toàn bộ pipeline bằng duy nhất 2 lệnh: `python main.py align --book ALL` và `python main.py validate`.

2. **Quy trình phát hiện lỗi đa lớp (Multi-layer Automated Audit)**:
   - **Kiểm tra đồng nhất & QA cấu trúc (`main.py validate`, `src/exporter_and_qa.py`)**: Kiểm tra 4 cột cố định, không thiếu vế bắt buộc, không sót nhãn chú thích, khớp 100% từng ô giữa `.tsv` – `.xlsx` (`DONG_HANG`) – 4 tệp `03_text_sach/*.txt` (chuẩn UTF-8 NFC), kiểm tra tỷ lệ độ dài Việt/Hán và đối chiếu số đếm.
   - **Quét lệch hàng tự động (`tools/detect_drift.py`)**: Quét 5 nhóm lỗi tiềm ẩn trên toàn bộ `8.955` dòng nội dung: (a) lệch số chữ Hán–số âm tiết Dịch âm và cụm lệch liên tiếp ≥ 3 dòng; (b) rò rỉ tiểu sử/chú thích (Type B); (c) dồn nhiều câu vào một hàng (Type C); (d) dòng Hán ngắn/vỡ ≤ 2 chữ nhưng Việt dài; (e) lỗi ranh giới chuyển trang của `VPO_02`.
   - **Đối chiếu ảnh scan 300 DPI trực tiếp (`CV04_VPO_0x/01_nguon/*.png`) & giao diện Streamlit (`web_app/app.py`)**: Mọi cụm/ô bị gắn cờ đều được mở ảnh scan gốc để kiểm chứng từng chữ trước khi đưa vào tệp cấu hình.

3. **Kiểm toán xác suất bằng mẫu ngẫu nhiên độc lập (Vòng 4)**:
   - Rút mẫu ngẫu nhiên các dòng trên toàn tập dữ liệu và soi trực tiếp từng dòng với ảnh scan gốc để ước lượng tỷ lệ lỗi thực tế bằng khoảng tin cậy Wilson 95%:
     - Đầu đợt Vòng 4 (trước khi sửa OCR): `50 / 600` dòng lỗi = **`8,3%`** (CI 95%: `6,4% – 10,8%`).
     - Sau Vòng 4 (mẫu ngẫu nhiên mới): `18 / 300` dòng lỗi = **`6,0%`** (CI 95%: `3,8% – 9,3%`) — khẳng định với độ tin cậy 95% tỷ lệ lỗi toàn cục **dưới `10%`** (và cả 18 ca phát hiện trong mẫu mới cũng đã được sửa bổ sung).

4. **Bộ kiểm thử hồi quy tự động (`tests/test_suite.py`)**:
   - Duy trì **20 ca kiểm thử tự động (`unittest`)** kiểm tra toàn bộ pipeline: tách 4 tệp sạch không còn `viet.txt`/`phien_am.txt`, khớp vòng lặp `TSV == XLSX`, bảo toàn `[MASK]`, 4/4 thành viên ≥ `2.000` cặp hợp lệ, `0` dòng chờ Batch B trên `DOI_CHIEU_TUNG_DONG.xlsx`, và `0` hồi quy trên tất cả các nhóm lỗi drift.

---

## 4. Tổng kết chỉ số Trước và Sau khi sửa

| Chỉ số đánh giá | Bản nộp cũ (30/11) | Bản nộp lại sau Vòng 4 (21/12) |
| :--- | ---: | ---: |
| Số trang OCR / đầu vào dóng hàng | `1.584` / `1.555` | **`1.600` / `1.570`** (`+16` trang Batch A) |
| Tổng số dòng (`TSV == XLSX == 4 TXT`) | `8.530` | **`9.488`** (`533` tiêu đề + `8.955` nội dung) |
| Số cặp hợp lệ duy nhất (`4/4 ≥ 2.000`) | Chưa tách theo người | **`8.805`** (Hiếu `2.152`, Khánh `2.245`, Khoa `2.214`, Kin `2.194`) |
| Hàng sai ghép/ranh theo bảng chấm Vòng 1 | `3.649 / 7.896` (`46,21%`) | **`0`** (`3.649/3.649` đã dóng lại 100%) |
| Tệp văn bản sạch `03_text_sach/` | 2 tệp (`han.txt`, `viet.txt` gộp) | **4 tệp tách lớp NFC** (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`) |
| Cụm lệch âm ≥3 / Type B / Type C / Ranh trang | Nhiều cụm dồn & lọt tiểu sử | **`0 / 0 / 0 / 0`** |
| Cờ QA tự động toàn cục | `~6%` | **`96 / 9.488` (`1,01%`)** (`VPO_03` chỉ còn `0,69%`) |
| Cờ lệch Hán–âm toàn cục | `> 680` | **`40`** (`VPO_01: 0`, `VPO_02: 30`, `VPO_03: 10`) |
| Tỷ lệ lỗi thực tế (mẫu ngẫu nhiên soi ảnh) | `46,21%` (sai ghép/ranh) | **`6,0%`** (`18/300`, Wilson CI 95%: `3,8–9,3%`) |
| Kiểm thử tự động (`unittest`) | `11/11` | **`20/20 PASS`** |
