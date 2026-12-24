# Tổng Hợp Quá Trình Hiệu Đính Và Phương Pháp Thực Hiện (Nhóm CV04)

Tài liệu này tổng hợp toàn bộ các hạng mục nhóm **CV04** (`24122033` Trần Trung Hiếu, `24122005` Lê Gia Khánh, `24122038` Phạm Chấn Khoa, `24122040` Cái Hoàng Bảo Kin) đã rà soát, khắc phục qua 4 vòng hiệu đính, cùng phương pháp kỹ thuật, công cụ và kết quả kiểm chứng chất lượng trước khi bàn giao.

---

## 1. Tổng Hợp Các Hạng Mục Đã Khắc Phục

| Hạng mục rà soát | Hạn chế ở bản đầu (Vòng 1) | Nội dung đã khắc phục (Vòng 2 → Vòng 4) | Tệp đối chiếu |
| :--- | :--- | :--- | :--- |
| **1. Dóng hàng & ranh giới câu** (`3.649` hàng sai ghép/ranh) | Sai ghép/ranh diện rộng ở 3 bộ sách; dồn nhiều câu Việt vào 1 hàng (`STT 6254–6261`); bài *Văn bia Trường Tân* (`STT cũ 7242–7253`) bị lọt tiểu sử Pháp Loa. | Dóng lại **100% (`3.649/3.649` hàng)** qua `451` cụm trong `config/realign_review.json` (hoàn tất Batch B1: `14` cụm / `295` hàng Hán hỏng và Batch B2, còn **`0` cụm chờ**). Loại sạch tiểu sử Pháp Loa ở *Văn bia Trường Tân* (`L4612–L4636`, 25 dòng); tách toàn bộ ca dồn đoạn (`STT 6254–6261` và các đoạn tương tự) về từng câu trọn ý (`type_c_dumps = 0`, `type_b_leakages = 0`). | `LICH_SU_SUA_STT.xlsx`, `DOI_CHIEU_TUNG_DONG.xlsx`, `2_KIEM_TOAN_CHAT_LUONG.md` |
| **2. Độ phủ nguồn & ranh trang** | `VPO_02` có dòng trượt/dính tiêu đề ở ranh chuyển trang; `VPO_03` bỏ sót 16 trang thơ Hán–Việt (`PDF 688–703`). | Khôi phục đủ **Batch A** (`VPO_03 PDF 688–703`, `16` trang / `89` dòng sạch + `16` ảnh PNG 300 DPI) và `PDF 493–495`; xử lý sạch lỗi ranh trang `VPO_02` (`page_boundary_issues = 0`), khôi phục nửa dưới `PDF 380` (*Thuật ý kiêm giản hữu nhân Mai Sơn Phủ*). Giữ nguyên câu chữ bản in, mọi khác biệt bản in ghi vào `GHI_CHU_BAN_IN.xlsx`. | `1_KIEM_KE_NGUON_VA_PHAN_CONG.md`, `GHI_CHU_BAN_IN.xlsx` |
| **3. Cấu trúc tệp sạch & sản lượng theo thành viên** | Gộp các lớp tiếng Việt vào 1 tệp `viet.txt`; chưa có truy vết sản lượng hợp lệ cho từng thành viên. | Xóa `viet.txt` và `phien_am.txt`; tách đúng **4 tệp UTF-8 NFC** (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`) khớp **100% từng ký tự** với `.tsv`/`.xlsx`. Bổ sung `VPO_0x_provenance.tsv` truy vết trang + thành viên; **4/4 thành viên đạt ≥ 2.000 cặp hợp lệ duy nhất** (`9.004` cặp). | `CV04_VPO_01..03/03_text_sach/`, `SAN_LUONG_THANH_VIEN.xlsx` |
| **4. Quét sạch Hán vỡ & hiệu đính OCR toàn cục** | Còn rải rác các dòng OCR rớt chữ Hán, sai dấu thanh dịch âm, nhầm giản thể/phồn thể và số chú thích thừa. | Bổ sung `213` cụm trong `config/polish_review.json` (xử lý 100% 17 ca Hán vỡ/rớt chữ) và **`12.733` bản sửa ô** đối chiếu ảnh scan trong `config/ocr_corrections.json`; đưa cờ QA toàn bảng xuống **`0,56%`** (`54/9.728`, thân bài `0,54%`), cờ lệch Hán–Âm còn **`0`**; mẫu cuối soi cả 4 cột có tỷ lệ lỗi nội dung **`8,7%`** (`13/150`). | `2_KIEM_TOAN_CHAT_LUONG.md`, `CV04_Report.pdf` |

---

## 2. Chi Tiết Các Đợt Hiệu Đính (Vòng 2 → Vòng 4)

1. **Vòng 2 (`config/realign_review.json` — `451` cụm)**:
   - Phủ 100% `3.649/3.649` hàng sai ghép/ranh (`VPO_01`: `73`, `VPO_02`: `125`, `VPO_03`: `253`), ghi nhận đủ ánh xạ `STT cũ → STT mới`, tác phẩm và trang nguồn trong `LICH_SU_SUA_STT.xlsx` và `DOI_CHIEU_TUNG_DONG.xlsx` (`8.530` dòng, `0` dòng chờ).
   - Khôi phục 16 trang Batch A (`VPO_03 PDF 688–703`), hoàn tất 14 cụm / 295 hàng Batch B1 (*Thơ Tuệ Trung*, *Tuệ Trung ngữ lục*, *Lê Văn Hưu sử luận*), hai bài *Trần Quốc Tuấn* (`PDF 393–396`) và toàn bộ bài *Văn bia Trường Tân* (`PDF 640–642`, nay `L4612–L4636`).
   - Cân bằng ranh giới phân công trong `config/member_splits.json` và bổ sung `src/provenance.py` xuất `VPO_0x_provenance.tsv`.
2. **Vòng 3 (`config/polish_review.json` — `213` cụm, gồm 2 cụm thêm ở R9)**:
   - Rà soát bổ sung toàn bộ các cụm có chênh lệch Hán–Dịch âm > `40%`, tỷ lệ Việt/Hán cực đoan, khuyết Dịch âm hoặc rớt chữ Hán (`VPO_01`: `14`, `VPO_02`: `87`, `VPO_03`: `103`), xử lý dứt điểm toàn bộ 17 ca Hán vỡ/rớt chữ và 4 ca kiểm toán mẫu cuối, khôi phục thêm `+4` câu thơ bị sót.
   - Tách và chuẩn hóa `03_text_sach/` thành 4 tệp UTF-8 NFC (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`), đồng bộ `.strip()` trong `src/corpus_pipeline.py` để khớp 1–1 từng ký tự với `.tsv`/`.xlsx`.
3. **Vòng 4 (`config/ocr_corrections.json` — `12.733` bản sửa, gồm phần thêm ở R9)**:
   - Bổ sung `12.733` bản sửa ô đối chiếu trực tiếp ảnh scan trên cả 4 cột (`VPO_01`: `2.277`, `VPO_02`: `1.632`, `VPO_03`: `8.824`) áp dụng qua `apply_cell_corrections`: sửa chữ Hán nhầm nét, giản thể → phồn thể, sai dấu thanh/âm tiết dịch âm, xóa số chú thích thừa, khôi phục các dòng chuyển trang và tiêu đề bị lệch ở `VPO_02` (`L82, L640, L724, L727–728, L807, L974, L1263, L1289, L1295–1296, L1303, L1323, L1641, L1925, L1939, L2082`) và các câu bị cụt/nhầm số đếm ở `VPO_03` (`L583, L730–731, L1203, L1267, L1904, L2324–2325, L3056–3059, L3194, L3549, L4096, L4318, L4350, L4376–4377, L5253–5254, L5490, L5557, L5819, L5834, L5907`).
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
   - Soi ngẫu nhiên trực tiếp ảnh scan với khoảng tin cậy Wilson 95%: cột Hán và Dịch âm giảm từ `8,3%` (`50/600`, CI 95%: `6,4–10,8%`) xuống `6,0%` (`18/300`, CI 95%: `3,8–9,3%`); mẫu cuối Vòng 4 soi cả 4 cột: `8,7%` (`13/150`, CI 95%: `5,1–14,3%`), hoặc `12,0%` nếu tính cả lỗi dấu câu nhỏ; hai mẫu ngày 25/12: `8,0%` (`12/150`, CI 95%: `4,6–13,5%`) và **`10,7%`** (`16/150`, CI 95%: `6,7–16,6%`), cả hai không có dòng ghép sai vị trí.
   - **20/20** ca kiểm thử tự động (`tests/test_suite.py`) kiểm chứng định dạng 4 cột, đồng nhất `TSV == XLSX == 4 TXT`, bảo toàn `[MASK]`, sản lượng 4/4 ≥ `2.000`, `0` dòng chờ trên `DOI_CHIEU_TUNG_DONG.xlsx` và `0` hồi quy drift.

---

## 4. Tổng Kết Chỉ Số Trước Và Sau Hiệu Đính

| Chỉ số đánh giá | Bản đầu (Vòng 1) | Bản hoàn thiện (Sau đợt đối chiếu cuối) |
| :--- | ---: | ---: |
| Số trang OCR / đầu vào dóng hàng | `1.584` / `1.555` | **`1.600` / `1.570`** (`+16` trang Batch A) |
| Tổng số dòng (`TSV == XLSX == 4 TXT`) | `8.530` | **`9.728`** (`551` tiêu đề + `9.177` nội dung) |
| Số cặp hợp lệ duy nhất (`4/4 ≥ 2.000`) | Chưa tách theo người | **`9.004`** (Hiếu `2.196`, Khánh `2.385`, Khoa `2.185`, Kin `2.238`) |
| Hàng sai ghép/ranh đã rà soát | `3.649 / 7.896` (`46,21%`) | Đã rà 3.649 mục, xem kết quả đợt cuối bên dưới |
| Tệp văn bản sạch `03_text_sach/` | 2 tệp (`han.txt`, `viet.txt` gộp) | **4 tệp tách lớp NFC** (`han.txt`, `dich_am.txt`, `dich_nghia.txt`, `dich_tho.txt`) |
| Cụm lệch âm ≥3 / Type B / Type C / Ranh trang | Nhiều cụm dồn & lọt chú thích | **`0 / 0 / 0 / 0`** |
| Cờ QA tự động (toàn bảng / thân bài) | `~6%` | **`54 / 9.728` (`0,56%`)** / **`50 / 9.177` (`0,54%`)** |
| Cờ lệch Hán–Âm toàn cục | `> 680` | **`0`** trên cả ba cuốn |
| Tỷ lệ lỗi thực tế (mẫu ngẫu nhiên soi ảnh) | `46,21%` (sai ghép/ranh) | **`10,7%`** (`16/150`, soi cả 4 cột, Wilson CI 95%: `6,7–16,6%`, lỗi từng chữ, 0 dòng sai ghép, đo trước khi sửa 116 ô cuối) |
| Kiểm thử tự động (`unittest`) | `11/11` | **`20/20 PASS`** |

## 5. Đối chiếu cuối theo ảnh 300 DPI

Hai danh sách ghi 155 mục cần dóng và 62 mục cần xác minh theo STT bản đầu. Bản chỉ dẫn quy các mục này về các dải dòng của từng cuốn tại mốc `6414997`. Nhóm đã đối chiếu toàn bộ các dải với ảnh. Một STT có thể liên quan nhiều dòng và một dòng có thể chứa nhiều STT. Bảng dưới tính theo dải, mỗi dải chọn một cách xử lý chính.

| Phạm vi | Dóng lại | Sửa chữ hoặc khôi phục | Giữ theo bản in | Tổng dải |
| --- | ---: | ---: | ---: | ---: |
| Cần dóng lại | 64 | 21 | 1 | 86 |
| Đề xuất | 4 | 13 | 37 | 54 |
| Hai danh sách sau khi bỏ dải trùng | 67 | 34 | 38 | 139 |
| Sửa riêng VPO_03 dòng 5962 | 0 | 1 | 0 | 1 |

Dải 615–617 của VPO_01 có mặt ở cả hai danh sách. Ở dòng 810, bài thơ in chung ý cha và mẹ trong câu đã có ở dòng 811. Nhóm giữ trống phần thơ ở 810 để tránh chép lặp. Các quyết định, kể cả những chỗ khuyết, được lưu tại [Ghi chú bản in](GHI_CHU_BAN_IN.xlsx). [Lịch sử sửa](LICH_SU_SUA_STT.xlsx) ghi riêng 140 dải của đợt này theo số dòng từng cuốn. Cột STT của [Đối chiếu từng dòng](DOI_CHIEU_TUNG_DONG.xlsx) vẫn dùng số thứ tự toàn nhóm của bản đầu.

Trong VPO_03, đoạn từ thủy giác đến vọng tâm được khôi phục từ PDF 29–32. Cụm 461–462 được gộp để giữ trọn lời về sự hối tiếc. Nhan đề Giang thôn thu vọng được tách khỏi câu đầu và hai nửa nhan đề bài đề quạt được nối lại. Tại dòng 5962, chỉ chữ Hán và âm đọc đổi thành 空翠 và Không thúy. Tổng dòng từng cuốn không đổi trong đợt này.

## Bổ sung sau khi đối chiếu các dải dòng

- **VPO_02.** Bổ sung nghĩa của “Chim ba chân đậu trên mũ.” vào cuối dòng 13 và “Mặt trời lặn về phía tây,” vào đầu dòng 306. Ở dòng 1270, bỏ phần lặp do cấu hình thêm thừa để hai dòng 1269 và 1270 khớp hai câu in.
- **VPO_03.** Đối chiếu lạc khoản trên PDF 441, 444 và 446. Dòng 3793 tách phần đọc tên và chức danh khỏi bản dịch. Dòng 3794 ghi ngày dựng bia năm 1293, dòng 3795 ghi ngày khắc lại năm 1822.
- **Khôi phục tác phẩm.** Dùng dòng kết của *Phiến minh* làm mốc trong `polish_review.json`, chép tiếp 11 nhan đề và 58 dòng nội dung từ ảnh. Bài *Mai* in chữ 雲 nhưng ghi âm “tuyết”. Giữ cả hai cách ghi. Các dải mới mang mã R6 trong [lịch sử sửa](LICH_SU_SUA_STT.xlsx).
- **Kiểm tra.** Đối chiếu từng ô với phiên bản trước, kiểm tra trang nguồn, tỷ lệ dòng trùng và các mốc tiêu đề. Cả 4.040 dòng được bảo vệ giữ nguyên sau bước bổ sung.
- **Hiệu đính 17 ô trước mốc 62e112b.** VPO_01 sửa cách ghi tên riêng và dấu câu, trong đó có “Tấn-Tổ” ở PDF 248 và “Đỗ-Phủ” ở PDF 330. VPO_02 khôi phục dấu ba chấm sau “hốt” ở PDF 516. VPO_03 đánh dấu chỗ khuyết sau 道 ở dòng 3762, sửa âm đọc và dấu câu ở các dòng 3793, 4715, 4807 và bỏ chữ 夜 chép thừa trước 夢 ở dòng 5434 theo PDF 748.

## Rà soát theo ảnh gốc (R7)

Đối chiếu 73 ô trên 48 dòng, gồm 36 ô ở VPO_01, 5 ô ở VPO_02 và 32 ô ở VPO_03. Những thay đổi gồm phân biệt 問 và 聞, khôi phục nhan đề “NHỚ VỢ THỨ, TÌNH CỜ LÀM THÀNH” trên PDF 257 và trả lại âm “hoài” của 懷 trên PDF 91. [Lịch sử sửa](LICH_SU_SUA_STT.xlsx) ghi từng dòng và trang đối chiếu.

Bảng truy vết được cập nhật cho 156 dòng. Nhóm giữ nguyên thứ tự, số dòng, 4.040 dòng đã khóa và tổng số cặp hợp lệ. Các khác biệt phát hiện ở dòng đã khóa được ghi trong [Ghi chú bản in](GHI_CHU_BAN_IN.xlsx).

## Đối chiếu ngày 23/12 (R8)

Bản rà ghi 189 dòng lỗi đủ điều kiện tính điểm. Danh sách đi kèm gồm 196 vị trí khi tính cả dòng ngữ cảnh, chia thành 94 dải. Trong bảng 8.530 STT ban đầu, 161 STT mang kết luận còn lỗi. Một STT có thể ứng với nhiều dòng và nhiều STT có thể cùng chỉ một lỗi. Các số này dùng những đơn vị đếm khác nhau.

| Sách | Dải rà | Dòng kèm ngữ cảnh | Dải đã xử lý trước R8 | Dải hiệu đính thêm |
| --- | ---: | ---: | ---: | ---: |
| VPO_01 | 25 | 50 | 19 | 6 |
| VPO_02 | 16 | 28 | 15 | 1 |
| VPO_03 | 53 | 118 | 49 | 4 |
| Tổng | 94 | 196 | 83 | 11 |

Trong [bảng đối chiếu](DOI_CHIEU_TUNG_DONG.xlsx), trang RA_SOAT nối từng dải với trang PDF và số dòng bàn giao. Trang DONG_HANG giữ mười cột đầu của 8.530 STT. Hai cột cuối ghi trạng thái và vị trí của bản rà, còn phản hồi và trang sau sửa dùng địa chỉ bản nộp. Với 629 STT chưa chốt vị trí, nhóm chỉ ghi mốc có căn cứ. Không gán lỗi theo suy đoán. Các mảnh ghép vào nhan đề hoặc câu hoàn chỉnh không được tính thêm.

R8 có 41 mục trong [lịch sử](LICH_SU_SUA_STT.xlsx), gồm 7 cụm dóng sau bước OCR, 31 mục hiệu đính ô và 3 mục đối chiếu trang nguồn, dấu câu. Cấu hình kiểm tra bốn trường đầu vào trước khi thay cụm. Các dòng 603–666 của VPO_01 và 5519–5818 của VPO_03 dịch lên một vị trí. Trong VPO_01, câu về mười năm cố tri ở 614, câu về tai ương ở 674 và câu về cha mẹ ở 811. VPO_03 dòng 1542 bắt đầu bằng 人之 và “nhân chi”. Hai câu đảo ý trên PDF 760 cùng ở 5517 theo thứ tự của từng lớp. Hai câu kết Giang trung dạ cảnh trên PDF 822 tách thành 5818–5819. Dòng 5962 vẫn là 空翠 và Không thúy.

Mười lăm ô thuộc nhóm đã khớp ranh được ghi trong [kiểm toán](2_KIEM_TOAN_CHAT_LUONG.md). [Ghi chú bản in](GHI_CHU_BAN_IN.xlsx) nêu 31 trường hợp khuyết hoặc lược. Đoạn từ thủy giác đến vọng tâm và bốn câu cuối Tặng Nghĩa Xuyên công II đã được đối chiếu lại, không chép trùng.

## Bổ sung theo nguồn và chỉ dẫn trang ngày 25/12 (R9)

Nhóm so bảng với mục lục in của từng cuốn, rồi soi ảnh ở những ô dịch trống có dấu hiệu bị sót.

| Việc đã làm | Phạm vi | Kết quả |
| --- | --- | --- |
| Thêm tác phẩm còn thiếu | VPO_03 bài 67, 68, 72, 74, 109, 207, 330 | 167 dòng, 6127–6293 |
| Thêm bài từ còn thiếu | VPO_02, biển gỗ nhà thờ họ Nguyễn Huy, PDF 409–410 | 4 dòng, 2255–2258 |
| Chép câu dịch vào ô trống hoặc còn thiếu | VPO_01 | 24 dòng |
| Chép bản dịch thơ thứ hai | VPO_03, 14 bài | Cùng ô Dịch thơ, sau dấu ` / ` |
| Sửa chữ và dấu câu theo ảnh | VPO_01, VPO_02, VPO_03 | 402 ô trên 380 dòng sửa qua ba đợt và 17 ô trước đó, ghi từng dòng trong lịch sử sửa |
| Bổ sung chữ đầu hoặc cuối câu bị thiếu | VPO_03 dòng 2328, 2337, 2825, 2845, 4131, 5289, 5691, 5695 | Đủ cả Hán và dịch âm |
| Ghi nguồn khuyết hoặc lược | Ba cuốn | Thêm 32 mục trong [Ghi chú bản in](GHI_CHU_BAN_IN.xlsx) |
| Bổ sung trang nguồn | Bảng đối chiếu 8.530 STT | 1.551 ô trống trước đây đều đã có trang |

Các dòng mới đặt ở cuối bảng để số dòng cũ không đổi. Trong 629 STT mang trạng thái “Chưa chốt vị trí”, 579 STT chỉ xác định được vùng trang nằm giữa hai dòng đã chắc. Bảng nói rõ điều này và không gán số dòng TSV.

Khi sách không in câu dịch riêng, nhóm để trống ô và ghi vào danh sách nguồn khuyết. Nhóm không tự dịch bù. [Lịch sử sửa](LICH_SU_SUA_STT.xlsx) có 452 mục R9 với dòng, trang PDF và nội dung đã sửa.
