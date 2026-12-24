# Kiểm Kê Nguồn Dữ Liệu, Ngoại Lệ Bản In Và Phân Công Nhóm CV04

Tài liệu tổng hợp kiểm kê 3 bộ sách nguồn scan, danh sách các trang loại trừ và bài khuyết bản gốc, cùng phân công khối lượng và sản lượng hợp lệ của 4 thành viên nhóm **CV04**.

---

## 1. Bảng Kiểm Kê 3 Bộ Sách Nguồn

| Trường | `CV04_VPO_01` (`VPO_01`) | `CV04_VPO_02` (`VPO_02`) | `CV04_VPO_03` (`VPO_03`) |
| :--- | :--- | :--- | :--- |
| **Tên tài liệu** | *Hán Văn Tinh Túy* (Lãng Nhân) | *Thể loại từ Việt Nam thời trung đại: Văn bản – Tác giả – Tác phẩm* (Phạm Văn Ánh) | *Thơ văn Lý–Trần*, Tập II, Quyển Thượng (Nguyễn Huệ Chi chủ biên) |
| **Loại nguồn** | Thơ / văn cổ song ngữ | Từ khúc Việt Nam trung đại | Thơ / văn xuôi / bia ký Lý–Trần |
| **Tệp gốc (`raw_data/`)** | `Hán văn tinh tuý - Lãng Nhân.pdf` | `Thể loại từ VN thời trung đại - Phạm Văn Ánh.pdf` | `Thơ văn Lý-Trần tập 2 - Nguyễn Huệ Chi.pdf` |
| **Định dạng** | PDF Scan (`386` tr) | PDF Scan (`645` tr, text layer lỗi chữ Hán) | PDF Scan (`965` tr) |
| **Phạm vi hợp lệ** | Sách `1..375` (`PDF 7..381`), **375 trang OCR** và **375 trang nạp dóng hàng** | Phần Ba đến đầu Phụ lục 2 (`sách 127–540`, `PDF 134–547`), **414 trang OCR** và **408 trang nạp dóng hàng** | Sách `19–863` (`PDF 17–861`), **811 trang OCR** (đã bổ sung Batch A `688–703`) và **787 trang nạp dóng hàng** |
| **Công thức lệch trang** | `pdf_page = book_page + 6` | `pdf_page = book_page + 7` *(sách `1..593`)* | `book_page = pdf_page + 2` *(từ `PDF 7`)* |
| **Ghi chú xử lý** | Bài *Thạch Hào lại* (`PDF 100`) và *Thu dạ lữ hoài ngâm* (`PDF 367–381`) để trống cột Dịch nghĩa theo đúng bản in | Phần Một, Phần Hai (`PDF 8–133`) và `PDF 548–645` nằm ngoài phạm vi OCR; Phụ lục 3 (`PDF 552–604`) dùng để kiểm kê đối chiếu | Bổ sung bản dịch nghĩa bài 3 (*Thiền tông chỉ nam tự*) bù trang `PDF 25` bị trắng từ bản đối chiếu của nhóm |

---

## 2. Kiểm Kê Trang Loại Trừ Và Bài Khuyết Bản Gốc

### 2.1. Các dải trang loại trừ và khôi phục theo PDF gốc

| Cuốn | Dải PDF | Trang sách | Nội dung xác minh trực tiếp trên ảnh scan | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| `VPO_02` | `378–379` | `371–372` | 4 bài từ Chữ Nôm của Phạm Thái (trích *Sơ kính tân trang*, `A.1390`/`AB.275`), chỉ in phiên âm Quốc ngữ, không có nguyên văn chữ Hán | Loại trừ hợp lệ |
| `VPO_02` | `380` | `373` | Nửa trên: Chữ Nôm Phạm Thái; nửa dưới: tiểu sử Hồ Xuân Hương + tiêu đề & 2 câu đầu *Thuật ý kiêm giản hữu nhân Mai Sơn Phủ* (`花飄飄，木蕭蕭，`) | Đã khôi phục phần mở đầu qua `config/realign_review.json` |
| `VPO_02` | `545–547` | `538–540` | Phụ lục 2: bảng danh mục sách & điệu từ (không phải văn bản song ngữ) | Loại trừ hợp lệ |
| `VPO_03` | `25` | `27` | Trang scan trắng; giữ trống cột Dịch âm `L89–L149`, bổ sung Dịch nghĩa *Thiền tông chỉ nam tự* | Đã bổ sung Dịch nghĩa |
| `VPO_03` | `323–324` | `325–326` | Thuần `CHÚ THÍCH` `(3)–(28)` (không có nguyên văn chính văn mới) | Loại trừ hợp lệ |
| `VPO_03` | `493–495` | `495–497` | Cuối bài *Thầy trò hỏi đáp* (nửa dưới `495` sang *Cư trần lạc đạo phú*) | Đã khôi phục phần hỏi đáp từ ảnh gốc |
| `VPO_03` | `496–525` | `498–527` | Bài 205 *Cư trần lạc đạo phú* (thuần Chữ Nôm) | Loại trừ hợp lệ |
| `VPO_03` | `526–535` | `528–537` | Thuần `CHÚ THÍCH` cho *Cư trần lạc đạo phú* | Loại trừ hợp lệ |
| `VPO_03` | `688–703` | `690–705` | Thơ Hán–Việt thuần túy từ Bài 268 (*Mai hoa*) đến hết Bài 284 (đủ 4 lớp văn bản) | **Đã khôi phục (Batch A — 16 trang, 89 dòng sạch)** |
| `VPO_03` | `704–714`, `716` | `706–716`, `718` | Bài 285 *Vịnh Vân Yên tự phú* và chú thích, bài 286 *Tức cảnh* (PDF 716) đều bằng chữ Nôm hoặc không có cặp Hán–Việt | Loại trừ hợp lệ |

### 2.2. Bài từ khuyết một phần chữ Hán & Phụ lục 3 (`VPO_02`)

**Ba bài tàn khuyết một phần chữ Hán trong Phần Ba (giữ nguyên phần còn lại theo bản in):**

| STT | Tác giả | Bài / Điệu từ | Trang sách / PDF | Chi tiết khuyết |
| :-: | :--- | :--- | :-: | :--- |
| 1 | Lý Đạo Tái (Huyền Quang) | *Tây giang nguyệt* (*"Bạch thước thị hà ứng triệu..."*) | `131–133` / `138–140` | Khuyết hạ phiến (4 câu sau đánh dấu `[...]`) |
| 2 | Nguyễn Huy Oánh | *Toại sơ hành trạng* (*Quế chi hương*) | `214–218` / `221–225` | Khuyết 1 chữ câu cuối, ghi `霸橋[MASK]詩` |
| 3 | Phạm Nguyễn Du | *Hành hương tử* (*Mậu Tuất niên tự kinh hồi Nghệ...*) | `296–297` / `303–304` | Khuyết hạ phiến (8 câu sau do mất tờ 30) |

**Thống kê Phụ lục 3 (`PDF 552–604` — ảnh chụp nguyên bản chữ Hán dùng để kiểm kê đối chiếu):**

| STT | Quyển / Tác giả | Nguồn | Trang sách / PDF | Đã dịch ở Phần Ba | Chỉ có chữ Hán |
| :-: | :--- | :--- | :-: | :--- | :--- |
| 1 | *Thạc Đình di cảo* — Nguyễn Huy Oánh | `A.3135` | `547–556` / `554–563` | `9/9` bài từ | `0` bài từ |
| 2 | *Hoa Thiều ngâm lục* — Phan Huy Chú | `A.2041` | `557–566` / `564–573` | `1` Tựa + `8/8` bài từ | `9` bài thơ thất ngôn đi kèm |
| 3 | *Lưu Hương kí* — Hồ Xuân Hương | `HN.336` | `567–571` / `574–578` | `4/4` bài từ | `1` bài *Thu tứ ca* + lời ghi |
| 4 | *Cổ Duệ từ* — Nguyễn Phúc Miên Thẩm | *Từ học quý san* (1936) | `572–596` / `579–604` | `6/114` bài từ + Bạt | `108` bài từ (`98` đề mục) |

---

## 3. Phân Công 4 Thành Viên Và Sản Lượng Hợp Lệ (Sau đợt đối chiếu cuối)

Toàn bộ **1.600 trang OCR** (`1.599` trang phân công + trang tiêu đề `PDF 7` của `VPO_01`) được cấu hình trong [`config/member_splits.json`](../config/member_splits.json) và truy vết từng dòng tại `CV04_VPO_0x/04_dong_hang/VPO_0x_provenance.tsv`:

| Thành viên | Mã | `VPO_01` (PDF / cặp hợp lệ) | `VPO_02` (PDF / cặp hợp lệ) | `VPO_03` (PDF / cặp hợp lệ) | Trang OCR | Tổng nội dung | Cặp hợp lệ (bỏ trùng) | Tiêu đề | Định mức ≥ 2.000 |
| :--- | :---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :---: |
| **Trần Trung Hiếu** | `hieu` | `102–195` (`296`) | `238–341` (`533`) | `153–322` (`1.367`) | `368` | `2.214` | **`2.196`** | `133` | Đạt (`+196`) |
| **Lê Gia Khánh** | `khanh` | `196–289` (`297`) | `342–444` (`513`) | `323–647` (`1.575`) | `489` | `2.398` | **`2.385`** | `186` | Đạt (`+385`) |
| **Phạm Chấn Khoa** | `khoa` | `8–101, 7` (`244`) | `134–237` (`498`) | `17–152` (`1.443`) | `334` | `2.321` | **`2.185`** | `85` | Đạt (`+185`) |
| **Cái Hoàng Bảo Kin** | `kin` | `290–381` (`315`) | `445–547` (`532`) | `648–861` (`1.391`) | `409` | `2.244` | **`2.238`** | `147` | Đạt (`+238`) |
| **Tổng nhóm CV04** | | **375 tr / 1.152** | **414 tr / 2.076** | **811 tr / 5.776** | **1.600** | **9.177** | **`9.004`** | **551** | **Đạt 4/4** |

- Toàn bộ tập dữ liệu sau đợt đối chiếu cuối gồm **9.728 dòng** (`551` dòng tiêu đề + `9.177` dòng nội dung, còn **`9.004` cặp hợp lệ duy nhất** khi loại bỏ trùng lặp).
- Khi sửa trang nguồn, nhóm tính lại người phụ trách theo trang Hán và bảng phân công. Số cặp hợp lệ toàn nhóm giữ nguyên.
- Chi tiết sản lượng và đối chiếu lưu tại [SAN_LUONG_THANH_VIEN.xlsx](SAN_LUONG_THANH_VIEN.xlsx), [LICH_SU_SUA_STT.xlsx](LICH_SU_SUA_STT.xlsx) và [GHI_CHU_BAN_IN.xlsx](GHI_CHU_BAN_IN.xlsx).

---

## 4. Quy Chuẩn Đầu Ra
- **4 cột cố định**: `Hán` – `Dịch âm` – `Dịch nghĩa` – `Dịch thơ`; mỗi tác phẩm có 1 dòng tiêu đề riêng trước nội dung chính; cột khuyết ở nguyên bản để `""`; chữ khuyết bản in ghi `[MASK]`.
- **Đồng bộ tệp bàn giao**: Mỗi thư mục `CV04_VPO_0x/` gồm `01_nguon/` (PNG 300 DPI), `02_ocr_tho/{han,viet}/` (JSON OCR thô), `03_text_sach/{han,dich_am,dich_nghia,dich_tho}.txt` (UTF-8 NFC, khớp 1–1 từng dòng với bảng dóng hàng), `04_dong_hang/VPO_0x_parallel.{tsv,xlsx}` (khớp 100% từng ô), `VPO_0x_provenance.tsv`, `qa_report.json`, `word_coverage_report.json` và `README.md`.

Khi tính sản lượng, nhóm chỉ tính lần xuất hiện đầu tiên của một bộ bốn trường nội dung. Sau khi nối trọn cụm “bọn chúng tôi”, VPO_03 dòng 1982 và 2250 trùng nhau. Toàn bộ ba cuốn có 173 dòng lặp. Các trang nguồn đã kiểm tra bằng ảnh được ưu tiên khi xác định thành viên.

## Các tác phẩm khôi phục từ ảnh VPO_03

Các bài này dùng ảnh đã có trong 811 trang OCR. Để giữ số dòng đã đối chiếu, nhóm đặt các bài sau *Phiến minh* theo thứ tự trang PDF và giữ số bài của sách trong bảng dưới. Mỗi dải TSV gồm một tiêu đề và các dòng nội dung. Khánh phụ trách 20 dòng nội dung đầu, Kin phụ trách 38 dòng tiếp theo.

| Bài in | Tác phẩm | PDF | Dòng TSV | Nội dung |
| ---: | --- | ---: | ---: | ---: |
| 155 | *Tặng Trần Quang Khải* | 414–415 | 6058–6060 | 2 |
| 182 | *Mai* | 460–461 | 6061–6065 | 4 |
| 193 | *Thiên-trường phủ* | 470–471 | 6066–6074 | 8 |
| 199 | *Quân tu ký* | 480 | 6075–6077 | 2 |
| 201 | *Trúc nô minh* | 482 | 6078–6082 | 4 |
| 302 | *Nguyệt trung quế* | 757–758 | 6083–6087 | 4 |
| 306 | *Vãn Tư đồ Văn Huệ Vương* | 763 | 6088–6096 | 8 |
| 314 | *Chu trung tức sự* | 775 | 6097–6105 | 8 |
| 315 | *Cúc* | 778 | 6106–6110 | 4 |
| 322 | *Nghệ-an hành điện* | 785 | 6111–6115 | 4 |
| 343 | *Cử thiện ác nhân vật dĩ thị hoàng tử luận* | 817 | 6116–6126 | 10 |
| | **Tổng** | | **69 dòng** | **58** |

### Các bài bổ sung khi so với mục lục in

Nhóm so 7 bài sau với mục lục và ảnh trang, rồi chép vào cuối bảng. Hiếu phụ trách 44 dòng nội dung của năm bài đầu, Khánh 108 dòng của bài 207, Kin 8 dòng của bài 330.

| Bài in | Tác phẩm | PDF | Dòng TSV | Nội dung |
| ---: | --- | ---: | ---: | ---: |
| 67 | *Điệu tiên sư* | 228–229 | 6127–6131 | 4 |
| 68 | *Thị chúng* | 229–230 | 6132–6136 | 4 |
| 72 | *Xuất trần* | 233 | 6137–6141 | 4 |
| 74 | *Tâm vương* | 235 | 6142–6146 | 4 |
| 109 | *Trừu thần ngâm* | 290–292 | 6147–6175 | 28 |
| 207 | *Thượng sĩ hành trạng* | 536–545 | 6176–6284 | 108 |
| 330 | *Bạch-đằng giang* | 795–796 | 6285–6293 | 8 |
| | **Tổng** | | **167 dòng** | **160** |

Trong VPO_02, bài từ thứ nhất trên biển gỗ nhà thờ họ Nguyễn Huy ở PDF 409–410 nằm tại dòng 2255–2258. Bài có bốn câu và không có nhan đề in riêng.

## Tra cứu nguồn theo bản rà 22/12

Trang RA_SOAT trong [bảng đối chiếu](DOI_CHIEU_TUNG_DONG.xlsx) chỉ rõ dòng bản nộp và trang PDF cho 94 dải. Dùng số PDF để mở ảnh tương ứng trong 01_nguon. Với các cụm qua trang, cột truy vết của TSV lưu một trang đại diện, bảng đối chiếu ghi dải cần mở.

| Sách | Dòng bản rà | Dòng bản nộp | PDF | Nội dung |
| --- | --- | --- | --- | --- |
| VPO_01 | 601–602 | 601 | 210–211 | Hai câu thơ diễn chung một ý |
| VPO_01 | 810–811 | 810–812 | 272–273 | Cha mẹ và triều thần |
| VPO_02 | 341–342 | 341–342 | 197–201 | Hán 197–198, âm 199, nghĩa 200, thơ 200–201 |
| VPO_03 | 183 | 183–187 | 29–32 | Hán 29, âm 30, nghĩa 31–32 |
| VPO_03 | 1541–1542 | 1541–1542 | 154–156 | Hán 154, âm 155, nghĩa 156 |
| VPO_03 | 1850–1853 | 1850–1853 | 185–186 | Căn do mũi. Hán và âm 185, nghĩa 186 |
| VPO_03 | 1981–1986 | 1981–1986 | 196–197 | Căn do lưỡi. Hán và âm 196, nghĩa 197 |
| VPO_03 | 2249–2254 | 2249–2254 | 215–216 | Căn do ý. Hán và âm 215, nghĩa 216 |
| VPO_03 | 4230–4233 | 4230–4233 | 585–587 | Hán và âm 585, nghĩa 586, thơ 587 |
| VPO_03 | 5517–5518 | 5517 | 760 | Gộp để giữ thứ tự in của cả bốn lớp |

[Ghi chú bản in](GHI_CHU_BAN_IN.xlsx) ghi vị trí và lớp bị khuyết hoặc lược cho 14 dòng VPO_01, 5 dòng VPO_02 và 12 dòng VPO_03. Đợt 25/12 thêm 32 mục khuyết hoặc lược. Phần lớn là câu của VPO_01 không có lời thơ riêng trong sách. Nhóm giữ nguyên các dấu khuyết, không tự bổ sung lời dịch.

Cột “Trang sau sửa” của bảng đối chiếu có trang PDF cho cả 8.530 STT. Khi chưa xác định được một dòng TSV duy nhất, ô này chỉ ghi vùng trang và nói rõ là chưa chốt dòng.
