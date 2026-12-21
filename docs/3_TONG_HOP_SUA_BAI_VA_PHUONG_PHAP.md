# Tổng Hợp Quá Trình Hiệu Đính Và Phương Pháp Thực Hiện (Nhóm CV04)

Tài liệu này tổng hợp toàn bộ các hạng mục nhóm **CV04** (`24122033` Trần Trung Hiếu, `24122005` Lê Gia Khánh, `24122038` Phạm Chấn Khoa, `24122040` Cái Hoàng Bảo Kin) đã rà soát, khắc phục qua 4 vòng hiệu đính, cùng phương pháp kỹ thuật, công cụ và kết quả kiểm chứng chất lượng trước khi bàn giao.

---

## 1. Tổng Hợp Các Hạng Mục Đã Khắc Phục

| Hạng mục rà soát | Hạn chế ở bản đầu (Vòng 1) | Nội dung đã khắc phục (Vòng 2 → Vòng 4) | Tệp đối chiếu |
| :--- | :--- | :--- | :--- |
| **1. Dóng hàng & ranh giới câu** (`3.649` hàng sai ghép/ranh) | Sai ghép/ranh diện rộng ở 3 bộ sách; dồn nhiều câu Việt vào 1 hàng (`STT 6254–6261`); bài *Văn bia Trường Tân* (`STT cũ 7242–7253`) bị lọt tiểu sử Pháp Loa. | Dóng lại **100% (`3.649/3.649` hàng)** qua `451` cụm trong `config/realign_review.json` (hoàn tất Batch B1: `14` cụm / `295` hàng Hán hỏng và Batch B2, còn **`0` cụm chờ**). Loại sạch tiểu sử Pháp Loa ở *Văn bia Trường Tân* (`L4612–L4632`, 25 dòng); tách toàn bộ ca dồn đoạn (`STT 6254–6261` và các đoạn tương tự) về từng câu trọn ý (`type_c_dumps = 0`, `type_b_leakages = 0`). | `LICH_SU_SUA_STT.xlsx`, `DOI_CHIEU_TUNG_DONG.xlsx`, `2_KIEM_TOAN_CHAT_LUONG.md` |
| **2. Độ phủ nguồn & ranh trang** | `VPO_02` có dòng trượt/dính tiêu đề ở ranh chuyển trang; `VPO_03` bỏ sót 16 trang thơ Hán–Việt (`PDF 688–703`). | Khôi phục đủ **Batch A** (`VPO_03 PDF 688–703`, `16` trang / `89` dòng sạch + `16` ảnh PNG 300 DPI) và `PDF 493–495`; xử lý sạch lỗi ranh trang `VPO_02` (`page_boundary_issues = 0`), khôi phục nửa dưới `PDF 380` (*Thuật ý kiêm giản hữu nhân Mai Sơn Phủ*). Giữ nguyên câu chữ bản in, mọi khác biệt bản in ghi vào `GHI_CHU_BAN_IN.xlsx`. | `1_KIEM_KE_NGUON_VA_PHAN_CONG.md`, `GHI_CHU_BAN_IN.xlsx` |
| **3. Cấu trúc tệp sạch & sản lượng theo thành viên** | Gộp các lớp tiếng Việt vào 1 tệp `viet.txt`; chưa có truy vết sản lượng hợp lệ cho từng thành viên. | Xóa `viet.txt` và `phien_am.txt`; tách đúng **4 tệp UTF-8 NFC** (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`) khớp **100% từng ký tự** với `.tsv`/`.xlsx`. Bổ sung `VPO_0x_provenance.tsv` truy vết trang + thành viên; **4/4 thành viên đạt ≥ 2.000 cặp hợp lệ duy nhất** (`8.785` cặp). | `CV04_VPO_01..03/03_text_sach/`, `SAN_LUONG_THANH_VIEN.xlsx` |
| **4. Quét sạch Hán vỡ & hiệu đính OCR toàn cục** | Còn rải rác các dòng OCR rớt chữ Hán, sai dấu thanh dịch âm, nhầm giản thể/phồn thể và số chú thích thừa. | Bổ sung `196` cụm trong `config/polish_review.json` (xử lý 100% 17 ca Hán vỡ/rớt chữ) và **`11.835` bản sửa ô** đối chiếu ảnh scan trong `config/ocr_corrections.json`; đưa cờ QA toàn bảng xuống **`0,70%`** (`66/9.488`, thân bài `0,68%`), cờ lệch Hán–Âm còn **`0`**; mẫu cuối soi cả 4 cột có tỷ lệ lỗi nội dung **`8,7%`** (`13/150`). | `2_KIEM_TOAN_CHAT_LUONG.md`, `CV04_Report.pdf` |

---

## 2. Chi Tiết Các Đợt Hiệu Đính (Vòng 2 → Vòng 4)

1. **Vòng 2 (`config/realign_review.json` — `451` cụm)**:
   - Phủ 100% `3.649/3.649` hàng sai ghép/ranh (`VPO_01`: `73`, `VPO_02`: `125`, `VPO_03`: `253`), ghi nhận đủ ánh xạ `STT cũ → STT mới`, tác phẩm và trang nguồn trong `LICH_SU_SUA_STT.xlsx` và `DOI_CHIEU_TUNG_DONG.xlsx` (`8.530` dòng, `0` dòng chờ).
   - Khôi phục 16 trang Batch A (`VPO_03 PDF 688–703`), hoàn tất 14 cụm / 295 hàng Batch B1 (*Thơ Tuệ Trung*, *Tuệ Trung ngữ lục*, *Lê Văn Hưu sử luận*), hai bài *Trần Quốc Tuấn* (`PDF 393–396`) và toàn bộ bài *Văn bia Trường Tân* (`PDF 640–642`, nay `L4612–L4632`).
   - Cân bằng ranh giới phân công trong `config/member_splits.json` và bổ sung `src/provenance.py` xuất `VPO_0x_provenance.tsv`.
2. **Vòng 3 (`config/polish_review.json` — `196` cụm)**:
   - Rà soát bổ sung toàn bộ các cụm có chênh lệch Hán–Dịch âm > `40%`, tỷ lệ Việt/Hán cực đoan, khuyết Dịch âm hoặc rớt chữ Hán (`VPO_01`: `14`, `VPO_02`: `87`, `VPO_03`: `95`), xử lý dứt điểm toàn bộ 17 ca Hán vỡ/rớt chữ và 4 ca kiểm toán mẫu cuối, khôi phục thêm `+4` câu thơ bị sót.
   - Tách và chuẩn hóa `03_text_sach/` thành 4 tệp UTF-8 NFC (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`), đồng bộ `.strip()` trong `src/corpus_pipeline.py` để khớp 1–1 từng ký tự với `.tsv`/`.xlsx`.
3. **Vòng 4 (`config/ocr_corrections.json` — `11.835` bản sửa)**:
   - Bổ sung `11.835` bản sửa ô đối chiếu trực tiếp ảnh scan trên cả 4 cột (`VPO_01`: `2.040`, `VPO_02`: `1.500`, `VPO_03`: `8.295`) áp dụng qua `apply_cell_corrections`: sửa chữ Hán nhầm nét, giản thể → phồn thể, sai dấu thanh/âm tiết dịch âm, xóa số chú thích thừa, khôi phục các dòng chuyển trang và tiêu đề bị lệch ở `VPO_02` (`L82, L640, L724, L727–728, L807, L974, L1263, L1289, L1295–1296, L1303, L1323, L1641, L1925, L1939, L2082`) và các câu bị cụt/nhầm số đếm ở `VPO_03` (`L583, L730–731, L1203, L1267, L1904, L2324–2325, L3056–3059, L3194, L3549, L4096, L4318, L4350, L4376–4377, L5253–5254, L5490, L5557, L5819, L5834, L5907`).
   - Giữ nguyên lỗi in gốc và dị thể của sách in; mọi ngoại lệ được ghi chú rõ tại `GHI_CHU_BAN_IN.xlsx`.

---

## 3. Phương Pháp Và Quy Trình Kỹ Thuật Sử Dụng

1. **Hiệu đính cấu hình hóa có kiểm tra neo & tái lập 100%**:
   - Không chỉnh sửa thủ công trực tiếp lên tệp xuất rời rạc; mọi thay đổi được lưu trong 4 tầng JSON (`print_review.json` → `realign_review.json` → `polish_review.json` → `ocr_corrections.json`).
   - Các cụm thay thế kiểm tra khớp chuỗi `expected_han` duy nhất và tự động cập nhật chỉ số tiêu đề; tầng sửa ô Vòng 4 kiểm tra khớp chính xác bộ ba `(stt, col, old)` trước khi thay `new`, ngăn ngừa sửa nhầm dòng.
   - Tái lập toàn bộ 3 bộ ngữ liệu chỉ bằng `python main.py align --book ALL` và kiểm định bằng `python main.py validate`.
2. **Phát hiện lỗi đa lớp kết hợp đối chiếu ảnh scan 300 DPI**:
   - **Kiểm định cấu trúc & QA (`main.py validate`, `src/exporter_and_qa.py`)**: Kiểm tra 4 cột cố định, không thiếu vế, không sót nhãn chú thích, khớp 100% giữa `.tsv`, `.xlsx` (`DONG_HANG`) và 4 tệp `.txt` (NFC), lọc bất thường độ dài Việt/Hán và số đếm.
   - **Quét lệch hàng tự động (`tools/detect_drift.py`)**: Quét 5 nhóm lỗi tiềm ẩn (lệch Hán–Âm & cụm lệch ≥3, rò rỉ tiểu sử/chú thích Type B, dồn đoạn Type C, Hán vỡ ≤2 chữ, ranh trang `VPO_02`).
   - **Đối chiếu ảnh gốc (`CV04_VPO_0x/01_nguon/*.png` & `web_app/app.py`)**: Mở trực tiếp ảnh scan 300 DPI để xác minh từng chữ Hán và Quốc ngữ trước khi ghi nhận vào cấu hình.
3. **Kiểm toán xác suất độc lập & bộ kiểm thử tự động**:
   - Soi ngẫu nhiên trực tiếp ảnh scan với khoảng tin cậy Wilson 95%: cột Hán và Dịch âm giảm từ `8,3%` (`50/600`, CI 95%: `6,4–10,8%`) xuống `6,0%` (`18/300`, CI 95%: `3,8–9,3%`); mẫu cuối soi cả 4 cột: **`8,7%`** (`13/150`, CI 95%: `5,1–14,3%`), hoặc `12,0%` nếu tính cả lỗi dấu câu nhỏ.
   - **20/20** ca kiểm thử tự động (`tests/test_suite.py`) kiểm chứng định dạng 4 cột, đồng nhất `TSV == XLSX == 4 TXT`, bảo toàn `[MASK]`, sản lượng 4/4 ≥ `2.000`, `0` dòng chờ trên `DOI_CHIEU_TUNG_DONG.xlsx` và `0` hồi quy drift.

---

## 4. Tổng Kết Chỉ Số Trước Và Sau Hiệu Đính

| Chỉ số đánh giá | Bản đầu (Vòng 1) | Bản hoàn thiện (Sau Vòng 4) |
| :--- | ---: | ---: |
| Số trang OCR / đầu vào dóng hàng | `1.584` / `1.555` | **`1.600` / `1.570`** (`+16` trang Batch A) |
| Tổng số dòng (`TSV == XLSX == 4 TXT`) | `8.530` | **`9.488`** (`533` tiêu đề + `8.955` nội dung) |
| Số cặp hợp lệ duy nhất (`4/4 ≥ 2.000`) | Chưa tách theo người | **`8.785`** (Hiếu `2.138`, Khánh `2.238`, Khoa `2.211`, Kin `2.198`) |
| Hàng sai ghép/ranh đã rà soát | `3.649 / 7.896` (`46,21%`) | **`0`** (`3.649/3.649` đã dóng lại 100%) |
| Tệp văn bản sạch `03_text_sach/` | 2 tệp (`han.txt`, `viet.txt` gộp) | **4 tệp tách lớp NFC** (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`) |
| Cụm lệch âm ≥3 / Type B / Type C / Ranh trang | Nhiều cụm dồn & lọt chú thích | **`0 / 0 / 0 / 0`** |
| Cờ QA tự động (toàn bảng / thân bài) | `~6%` | **`66 / 9.488` (`0,70%`)** / **`61 / 8.955` (`0,68%`)** |
| Cờ lệch Hán–Âm toàn cục | `> 680` | **`22`** (`VPO_01: 0`, `VPO_02: 22` tiền tố điệu từ, `VPO_03: 0`) |
| Tỷ lệ lỗi thực tế (mẫu ngẫu nhiên soi ảnh) | `46,21%` (sai ghép/ranh) | **`8,7%`** (`13/150`, soi cả 4 cột, Wilson CI 95%: `5,1–14,3%`) |
| Kiểm thử tự động (`unittest`) | `11/11` | **`20/20 PASS`** |
