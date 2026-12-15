# Kế hoạch sửa bài CV04 (theo phản hồi ngày 15/12/2026)

**Hạn nộp bản sửa: 23:59 ngày 21/12/2026.**
**Mốc bắt buộc: gửi mẫu cụm VPO_03 STT 7242–7253 trước khoảng 15:00 ngày 17/12 (48 giờ sau khi nhận phản hồi).**

---

## 1. Tình hình hiện tại

| Hạng mục | Điểm hiện tại | Lỗi chính |
| --- | --- | --- |
| Dóng hàng (6) | 3,23 | 3.649/7.896 hàng sai ghép/ranh (46%) |
| Độ phủ (2) | 1,0 | Nguồn chưa đưa đủ vào bảng; `viet.txt` gộp nhiều bản Việt |
| Hồ sơ (1) | 0,5 | Text sạch sai B8; chưa có sản lượng từng người |
| Số cặp/người (1) | 0–1 | Chưa có bằng chứng từng người đạt 2.000 cặp |
| **Tổng** | **4,7–5,7** | |

Tỷ lệ sai theo cuốn (tính trên số hàng được chấm):

| Cuốn | STT | Khớp | Sai | % sai | Cụm lỗi | Cụm dài nhất |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| VPO_01 | 1–1255 | 836 | 393 | 32% | 116 | 342–370 (29 hàng) |
| VPO_02 | 1256–3436 | 1.072 | 949 | 47% | 169 | 2166–2201, 2049–2084 (36 hàng) |
| VPO_03 | 3437–8530 | 2.339 | 2.307 | 50% | 422 | 3574–3628 (55 hàng), 5757–5800 (44 hàng) |

**Self-check đang báo sai.** README và `qa_report.json` ghi 4,49% lỗi (`passes_acceptance_threshold: true`), còn giảng viên đếm được 46%. Bộ cờ QA hiện chỉ xét độ dài, số đếm và ký hiệu, nên **không bắt được lỗi trượt hàng**. Báo cáo không được nói "đạt ngưỡng" khi chưa có kết quả rà bằng tay.

### 1.1. Các kiểu lỗi trong bảng rà

Đã đọc cột Nhận xét của 3.649 hàng sai. Lỗi gom thành 5 kiểu:

| # | Kiểu lỗi | Ví dụ | Nguyên nhân trong code |
| --- | --- | --- | --- |
| **A** | **Trượt 1–4 hàng ở văn xuôi**: Hán tách nhỏ hơn bản Việt nên cả đoạn sau bị đẩy lệch | 3574–3628, 2166–2172 | `aligner.align_work_sentences`: DP thiên về cặp 1–1, mất neo thì trượt dây chuyền |
| **B** | **Cột Việt lấy nhầm vùng chữ** (tiểu sử, chú thích, lời bình) thay cho bản dịch | 7240–7254: Hán văn bia Trường Tân ghép với tiểu sử Pháp Loa | `work_segmenter` không loại vùng tiểu sử/chú thích ở trang 643–644 |
| **C** | **Bài thơ dồn hết bản Việt vào hàng cuối**, hoặc hai bài gộp chung một hàng | 6254–6261 (8 câu Việt dồn vào 6261), 6253 (bài I + II) | `poetic_aligner` / `align_hvtt_facing_dich_tho`: khi số câu không khớp thì đổ phần dư vào hàng cuối |
| **D** | **Lệch ranh giới ở dịch thơ**: câu thơ Việt (lục bát, song thất) ứng vào hàng Hán kề bên | VPO_01: 4–5, 11–14, 20–22, 27–32 (khoảng 530 nhận xét có chữ "thơ") | Ghép số câu thơ theo tỉ lệ cố định, không kiểm tra theo nghĩa |
| **E** | **Ranh chuyển trang ở VPO_02**: tiêu đề dính vào thân bài, trượt cột, bỏ sót bản dịch | Việc 2 trong phản hồi | Ghép trang không nhận ra tiêu đề hoặc cột mới |

Thêm: 634 hàng "Ngoài mẫu số" là tiêu đề hoặc dòng lạc. Các hàng này **không được tính vào sản lượng**.

---

## 2. Mục tiêu bản sửa

| Hạng mục | Mục tiêu | Cách đo |
| --- | --- | --- |
| Dóng hàng | ≥ 90% khớp (≈ 5,4/6) | Tự rà bằng tay theo đúng tiêu chí của GV, có mẫu ngẫu nhiên |
| Độ phủ | 2/2 | Không còn phần nguồn bị bỏ; `03_text_sach` tách đúng từng bản |
| Hồ sơ | 1/1 | ZIP đúng cấu trúc, có changelog STT, `notes.xlsx`, báo cáo có số liệu thật |
| Số cặp/người | ≥ 2.000 cặp hợp lệ mỗi người | Bảng sản lượng theo thành viên, truy được về trang PDF |

> ⚠️ **Rủi ro sản lượng.** Hiện có 8.041 dòng nội dung, chỉ hơn định mức 8.000 khoảng 41 dòng. Mỗi lần **gộp** hai hàng (như "gộp 11–12") thì mất một cặp. Nếu gộp khoảng 25–30% số hàng sai, tổng sẽ rơi xuống còn ~7.000.
> **Quy tắc khi sửa:** ưu tiên **tách bản Việt** để giữ 1–1 (đơn vị nhỏ nhất còn trọn nghĩa). Chỉ gộp khi bản dịch thật sự không tách được. Song song, kiểm tra phần nguồn chưa nạp (xem Việc 2) để bù sản lượng.

---

## 3. Lịch làm việc (15/12 → 21/12)

| Ngày | Việc | Kết quả cần có |
| --- | --- | --- |
| **T2 15/12** | Họp 30 phút, chốt quy tắc sửa và chia việc. Thêm cột `page` / `member` (Việc 0). Copy sheet "Đối chiếu từng dòng" làm bảng theo dõi chung. | Bảng theo dõi có cột người phụ trách |
| **T3 16/12** | Sửa cụm mẫu **7242–7253** (cả 7240–7254 để đủ ngữ cảnh) bằng tay theo ảnh PNG 0643–0644. Sửa luôn 6253–6261. Viết code cho kiểu B và C. | Bản mẫu, ảnh gốc, ghi STT cũ → mới |
| **T4 17/12, sáng** | **Gửi mẫu cho GV** (trước 15:00). Trong lúc chờ: chạy công cụ phát hiện trượt hàng (Việc 1.2). | Email hoặc tin nhắn gửi mẫu |
| **T4 17/12 → T6 19/12** | Sửa hàng loạt theo cụm, mỗi người phụ trách trang của mình. Ưu tiên VPO_03, rồi VPO_02, rồi VPO_01. | Mỗi ngày ≥ 1/3 số cụm của mình |
| **T7 20/12** | Tách `03_text_sach` (Việc 3). Rà chéo ngẫu nhiên 100 hàng/người. Xuất TSV/XLSX, chạy `validate`. | Số liệu khớp thật |
| **CN 21/12** | Viết lại báo cáo, changelog, bảng sản lượng. Đóng ZIP và nộp **trước 20:00** để còn dư giờ. | ZIP nộp |

Nếu GV phản hồi rằng mẫu chưa đạt, dừng sửa hàng loạt và thống nhất lại cách làm trước khi làm tiếp.

---

## 4. Các việc cụ thể

### Việc 0 – Truy vết hàng → trang → người (làm đầu tiên)

Thiếu bước này thì không chấm được hạng mục "số cặp/người" và cũng không chia việc sửa theo người được.

- Khi `align` xuất hàng, lấy `line_id` của OCR (dạng `0017_han_000`) để biết trang PDF. Ghi ra một **file phụ** `04_dong_hang/VPO_0x_provenance.tsv` gồm các cột: `stt, page_han, page_viet, member, work_id, is_title`. **Không thêm cột vào TSV chính**, vì đề yêu cầu đúng 4 cột.
- Map `page → member` bằng `config/member_splits.json`.
- Từ file này, bổ sung cột `Trang` và `Người phụ trách` vào bảng theo dõi.

### Việc 1 – Dóng hàng (6 điểm)

**1.1. Sửa tay theo cụm, có ảnh gốc** (đây là phần chính)
- Làm theo **từng tác phẩm hoặc đoạn**, không sửa lẻ từng hàng. Với mỗi cụm sai, dò ngược lên đầu đoạn để tìm điểm bắt đầu trượt (đúng như GV dặn).
- Dùng `web_app` (Streamlit workbench) để xem ảnh PNG bên cạnh và sửa: tách, gộp, đẩy ô.
- **Không sửa chữ của bản in.** Lỗi dịch hoặc khác biệt có sẵn trong sách thì ghi vào `notes.xlsx`.
- Ghi vào cột "Phản hồi nhóm" và "Trang sau sửa" của bảng rà. Đây cũng chính là danh sách dải STT đã sửa mà GV yêu cầu.

**1.2. Công cụ hỗ trợ** (để tìm ra cụm sai còn sót, chứ không thay cho việc sửa tay)
- `tools/detect_drift.py`: với từng hàng, so phiên âm với Hán bằng từ điển âm Hán–Việt đã có trong `phonetic_verifier.py`. Âm đọc là bản ánh xạ gần như 1–1 với chữ Hán, nên khi Hán–âm khớp mà âm–nghĩa lệch theo từng dải thì đó là dấu hiệu trượt hàng. Cờ cần bật:
  - dải ≥ 3 hàng liên tiếp có điểm khớp thấp;
  - hàng có ô Việt rỗng nằm ngay trước một hàng có ô Việt dài gấp ≥ 3 lần trung vị (kiểu C);
  - ô Việt chứa từ khóa tiểu sử hoặc chú thích (`Tác phẩm:`, `Nay là huyện`, `Có sách chép`, `ông mất`, số chú thích…) (kiểu B).
- Sửa `aligner.align_work_sentences`: neo lại ở mỗi đầu đoạn, đầu trang và mỗi lần hai vế cùng có số đếm hoặc tên riêng. Chi phí cho bước `1-2`/`2-1` phải thấp hơn chi phí trượt.
- Sửa `poetic_aligner`: khi số câu Việt ≠ số câu Hán × hệ số thể thơ, **báo cờ, không đổ phần dư vào hàng cuối**. Tách bài theo số I/II/III trước khi dóng (trường hợp 6253).
- Sửa `work_segmenter`: loại vùng tiểu sử, chú thích, lời bình khỏi luồng bản dịch ở VPO_03 (trang 643–644 và các trang tiểu sử tác giả khác).

**1.3. Tự kiểm tra trung thực**
- Mỗi người rà ngẫu nhiên 100 hàng **của người khác** theo tiêu chí Khớp / Sai ghép/ranh.
- Báo cáo ghi tỉ lệ sai **từ mẫu rà tay này**, không dùng cờ tự động. Bỏ hoặc sửa các trường `passes_acceptance_threshold` trong `qa_report.json` để không gây hiểu lầm.

### Việc 2 – Độ phủ (2 điểm)

- **VPO_02, ranh chuyển trang:** lọc các hàng đầu và cuối mỗi trang, kiểm tra ba lỗi: tiêu đề dính vào thân, trượt cột, thiếu bản dịch (ví dụ có "dịch theo nguyên điệu" mà không có trong bảng).
- **Phần nguồn chưa nạp:** README ghi 1.584 trang OCR nhưng chỉ 1.555 trang được đưa vào dóng (VPO_02 thiếu 6 trang; VPO_03 thiếu 23 trang, ngoài ra trong `01_nguon` còn trống các dải 496–525 và 688–703). Cần mở từng trang để quyết định: trang đó là nội dung thì đưa vào bảng (bù sản lượng), không phải nội dung thì ghi lý do loại trong `docs/1_KIEM_KE_NGUON.md`.
- Thiếu bản dịch trong chính ấn bản gốc **không phải lỗi**: để trống cột và ghi vào `notes.xlsx`.

### Việc 3 – Thư mục, tệp, thống kê (hồ sơ 1 điểm)

- `03_text_sach/` tách thành: `han.txt`, `phien_am.txt`, `dich_nghia.txt`, `dich_tho.txt`. Nếu một bài thơ có **nhiều bản dịch thơ**, mỗi bản có file riêng hoặc có mã bản rõ ràng, **không gộp** vào `viet.txt`. Sửa hàm xuất trong `exporter_and_qa.py` và `corpus_pipeline.py`.
- Bảo đảm TSV và XLSX vẫn khớp 100% (`main.py validate`).
- Sheet `THONG_KE` và báo cáo cần có: số cặp hợp lệ **theo từng thành viên × từng cuốn × loại nguồn** (văn xuôi / thơ / văn bia…), không tính tiêu đề, không tính dòng xuất lặp.

### Việc 4 – Hồ sơ nộp lại

```text
<MãĐềTài>_<MSSV...>.zip
├── CV04_VPO_01..03/           # đã sửa; 03_text_sach tách file; 04_dong_hang TSV = XLSX
│   └── 04_dong_hang/VPO_0x_provenance.tsv
├── CHANGELOG_STT.xlsx         # STT cũ → STT mới, tác phẩm, trang nguồn, kiểu sửa (tách/gộp/đẩy/loại)
├── notes.xlsx                 # khác biệt có sẵn trong bản in, thiếu bản dịch trong ấn bản gốc
├── SAN_LUONG_THANH_VIEN.xlsx  # cặp hợp lệ theo người × cuốn × loại nguồn
├── Doi_chieu_tung_dong.xlsx   # bảng rà của GV, đã điền "Phản hồi nhóm" + "Trang sau sửa"
└── Bao_cao.pdf                # < 5 trang, số liệu thật, có mục "Đã sửa gì theo phản hồi"
```

---

## 5. Phân công đề xuất

Mỗi người sửa phần trang của **chính mình** (theo `member_splits.json`). Như vậy người đó chịu trách nhiệm và có bằng chứng cho sản lượng của mình. Ngoài ra mỗi người giữ thêm một việc chung:

| Người | Trang phụ trách (VPO_01 / 02 / 03) | Việc chung |
| --- | --- | --- |
| Khoa | 8–101 / 134–237 / 17–216 | Việc 2 (độ phủ VPO_02 + trang chưa nạp) |
| Hiếu | 102–195 / 238–341 / 217–415 | Việc 0 (provenance) + Việc 1.2 (công cụ phát hiện trượt, sửa aligner) |
| Khánh | 196–289 / 342–444 / 416–647 | **Cụm mẫu 7242–7253** (trang 643–644 thuộc phần của Khánh) + 6253–6261 |
| Kin | 290–381 / 445–547 / 648–861 | Việc 3 (tách `03_text_sach`, thống kê, `validate`) + đóng ZIP và báo cáo |

Có Việc 0 rồi thì đếm lại số cụm lỗi của từng người. Nếu chênh lệch quá nhiều thì chia lại.

## 6. Quy tắc khi sửa (để cả nhóm làm giống nhau)

1. Đơn vị nhỏ nhất còn trọn nghĩa; **ưu tiên tách hơn gộp**.
2. Không chia cơ học theo dấu câu nếu làm mất quan hệ dịch.
3. Không sửa chữ của bản in; lỗi OCR (dấu, ký tự) thì sửa theo ảnh.
4. Tiêu đề bài là một hàng riêng và không tính vào sản lượng.
5. Mỗi cụm sửa xong ghi vào bảng theo dõi: STT cũ, STT mới, trang, kiểu sửa, người sửa.
6. Sửa xong một tác phẩm thì đọc lại nguyên tác phẩm từ đầu đến cuối một lượt.
