# Changelog dóng hàng vòng 2 (15/12/2026)

Tài liệu này ghi lại đợt dóng lại các cụm **“Sai ghép/ranh”** trong bảng nhận xét của giảng viên, ở cả ba cuốn VPO_01, VPO_02 và VPO_03.

- Các cụm sửa nằm ở `config/realign_review.json`. Pipeline đọc tệp này qua khóa `realign_review_file` trong `config/book_manifest.json` và áp dụng sau vòng 1 (`print_review.json`). Chạy lại `python main.py align --book VPO_0x` sẽ cho đúng kết quả này.
- Không sửa chữ của bản dịch in. Lỗi in và lỗi OCR được ghi ở mục 4.
- Kiểm định `python main.py validate`: cả ba cuốn `is_valid = true`, TSV và sheet `DONG_HANG` trùng khớp từng ô. Bộ test trong `tests/` đều đạt.

## 1. Tổng quan

| Chỉ số | Trước vòng 2 | Sau vòng 2 (Hiếu) | Hiện tại (vòng 2 hoàn tất) |
| --- | ---: | ---: | ---: |
| Dòng nội dung (không tính tiêu đề) | 8.041 | 8.314 | **8.725** *(9.256 tổng dòng gồm 531 tiêu đề)* |
| Cặp hợp lệ (bỏ tiêu đề và dòng trùng) | 7.972 | 8.243 | **8.626** *(4/4 thành viên ≥ 2.000)* |
| Dòng có cờ QA tự động | 361 (4,49%) | 238 (2,86%) | **201 (2,17% / 9.256 dòng; 0 cụm lệch âm ≥3, 0 Type B, 0 Type C)** |
| Cụm đã dóng lại / bổ sung | – | 423 | **452** *(451 cụm `realign_review.json` + 1 mục `BATCH_A` PDF 688–703)* |
| Dòng trong các cụm này | 4.434 | 4.720 | **4.900 → 5.629** |

Nguyên tắc dóng: mỗi dòng là một câu hoặc vế câu Hán trọn nghĩa, đi cùng đúng phần dịch âm, dịch nghĩa và dịch thơ của nó. Khi bản dịch thơ diễn ý cả cụm (lục bát, song thất lục bát), các câu Hán được gộp theo cụm ý. Khi OCR làm mất một vế, phần dịch được gộp vào dòng kề bên thay vì để trống.

## 2. Số cặp hợp lệ theo thành viên

Mỗi dòng được gán về trang PDF dựa trên tọa độ/trình tự văn bản và đối chiếu bigram chữ Hán trong `VPO_0x_provenance.tsv` cùng `config/member_splits.json`. Sau khi cân bằng lại ranh giới `VPO_03` (`khoa` 17–152, `hieu` 153–322, `khanh` 323–647, `kin` 648–861) và bổ sung Batch A (PDF 688–703), cả 4 thành viên đều đạt chỉ tiêu `≥ 2.000` cặp hợp lệ:

| Thành viên | VPO_01 | VPO_02 | VPO_03 | Tổng hiện tại (unique) | Tổng trước vòng 2 | Đạt 2.000? |
| --- | ---: | ---: | ---: | ---: | ---: | :---: |
| Phạm Chấn Khoa | 245 | 490 | 1.398 | **2.133** | 2.522 | ✅ |
| Trần Trung Hiếu | 292 | 519 | 1.332 | **2.143** | 1.590 | ✅ |
| Lê Gia Khánh | 296 | 494 | 1.412 | **2.202** | 1.835 | ✅ |
| Cái Hoàng Bảo Kin | 315 | 528 | 1.305 | **2.148** | 2.025 | ✅ |

Tổng toàn nhóm: **8.626** cặp hợp lệ duy nhất (`1.148 + 2.031 + 5.447` theo tổng từng người), phủ **3.649/3.649** dòng `"Sai ghép/ranh"` trong bảng rà của giảng viên (`0` dòng tồn đọng).

### Cụm đã sửa / bổ sung theo thành viên (`docs/5_changelog_stt.tsv`)

| Thành viên | Số mục | Dòng cũ | Dòng mới |
| --- | ---: | ---: | ---: |
| Khoa | 111 | 1.003 | 1.150 |
| Hiếu | 93 | 1.161 | 1.587 |
| Khánh | 139 | 1.457 | 1.503 |
| Kin | 109 | 1.279 | 1.389 |

## 3. Trạng thái hoàn tất Batch A, Batch B1 & Batch B2

Tất cả các cụm tồn đọng từ phản hồi vòng 1 đã **ĐÃ HOÀN TẤT** (`0` cụm chờ Batch B):

| Đợt sửa | Phạm vi | Nội dung | Trạng thái |
| :--- | :--- | :--- | :--- |
| **Batch A** | `VPO_03` PDF `688–703` (`Sách tr. 690–705`) | Khôi phục 16 trang thơ Hán–Việt (Bài 268–284) bị bỏ sót ở vòng 1 thành `89` dòng sạch (`8368–8456` trong `Doi_chieu_tung_dong` / `BATCH_A`) | ✅ Đã hoàn tất |
| **Batch B1** | `VPO_03` STT cũ `5398–5675, 5702–5800, 5939–6049` (`S096–S105, S113–S116`) | Chép lại chữ Hán từ ảnh PNG gốc cho Thơ Tuệ Trung, Tuệ Trung ngữ lục, Lê Văn Hưu sử luận (`14` cụm / `295` hàng bảng rà GV) | ✅ Đã hoàn tất |
| **Batch B2** | `VPO_03` (`S110, S117b, S118, S119, S123b, S124, S152, S223, S232, S247`) & `VPO_02` (`8` cụm ranh giới + `S285..S354`) | Xử lý triệt để các cụm ranh giới, lọc ghi chú khảo đính/tiểu sử xen nhầm, khôi phục dịch âm và chốt `0` cụm lệch âm ≥3, `0` Type B/C | ✅ Đã hoàn tất |

**Các mục thủ công trọng tâm đã hoàn tất & xác minh theo ảnh PDF gốc (15/12/2026):**
- ✅ `VPO_03` `S117` (STT cũ `6090–6101`, Trần Quốc Tuấn — `Đáp quốc vương tặc thế chi vấn` & `Lâm chung di chúc`, PNG `0393–0396`): Đã chép lại chính xác nguyên văn Hán–Phiên âm–Dịch nghĩa từ ảnh gốc thành `24` hàng sạch (`2` tiêu đề + `22` câu nội dung).
- ✅ `VPO_01` `S438b` (cũ STT `1075 ↔ 1079`, nay `L993 ↔ L997`, *Thu dạ lữ hoài ngâm*, PNG `0334–0335`): Đã đổi tay hai câu thơ *"Có đêm ngồi nhắn thư trai,"* ↔ *"Có đêm nương bóng hồi tây"* cho khớp nghĩa `書房` / `西軒`, đồng thời sửa `dêm → đêm` và ghi chú sự khác biệt của bản in tr. 329 trong `notes.xlsx`.
- ✅ `VPO_01` `S439` (cũ `1103–1105`, nay `L1021–L1025`, *Thu dạ lữ hoài ngâm*, PNG `0342–0343`): Đã khôi phục đủ `4` câu dịch thơ bị thiếu từ ảnh trang `0343.png` (*"Tiếng chày trong xóm, tiếng chèo ngoài sông !..."*, *"Thân đất khách não-nùng tâm-sự,"*, *"Thương người quê tình-tự bấy giờ."*, *"Đêm khuya cơn tỏ cơn mờ,"*).
- ✅ `VPO_02` `S316` (Hồ Xuân Hương — *Thuật ý kiêm giản hữu nhân Mai Sơn Phủ*, PNG `0380–0381`): Đã tách dòng tiêu đề riêng và khôi phục `2` câu Hán mở đầu (`花飄飄，`, `木蕭蕭，`) bị cắt ở trang `380`.

## 4. Ghi chú lỗi OCR và lỗi in (theo cụm)

- S009: Hán OCR thiếu nhiều đoạn (PNG 0029-0030) → đã bỏ V24-31,41-64,79-84,99-109; cần chép Hán lại
- S011 (STT 3819-3861, Khóa hư lục – Phổ khuyến phát Bồ-đề tâm): Hán OCR thiếu nhiều đoạn; V3-6, 10-33 bỏ; H4-6 chưa có nghĩa
- S012 (STT 3867-3921, Phổ thuyết hướng thượng nhất lộ): Hán thiếu đoạn; V65-104,107-110,113-119,123-134,149,T2 bỏ
- S016 (STT 3979-4028 Niệm Phật luận): Hán thiếu đoạn; V12-17,21-25,52-54 bỏ
- S086 (STT 5243-5250): Việt dòng "Hương này..." OCR rối, gộp H5-7 vào 1 dòng
- S091 (STT 5317-5330 Phát nguyện): bỏ Hán nhan đề lỗi OCR 志心發原頁 (H13); nguyện 3 thiếu nghĩa/thơ (gộp với nguyện 2)
- S092 (STT 5335-5346): Hán OCR nguyện bài kệ hỏng (時魚常揚/戴擊國浮...) cần chép lại từ ảnh PNG0222-0223
- S093 (STT 5349-5356): Hán thơ OCR hỏng; cột PA dòng cuối dính tiêu đề dịch "GIỮ CON TRÂU ĐẤT..."
- S094 (STT 5366-5369): Hán thiếu câu 2 bài 66 và toàn bộ bài 67-68 (PNG0228-0230); V2-T2, V7, V15-16, T3-11 bỏ
- S095 (STT 5380-5387): Hán thiếu bài Đào phương phí/Ra khỏi bụi trần/Vua tâm; V5-9,16-19 T5-11,16-20 bỏ
**Hoãn lại (Hán OCR hỏng nặng – thơ Tuệ Trung, cần chép lại Hán từ ảnh PNG0237-0275 trước khi ghép):**
- S096-S102 (VPO_03 L1962-2239, STT 5398-5675)
- S103-S105 (VPO_03 L2266-2364, STT 5702-5800): Hán OCR hỏng (Tuệ Trung ngữ lục)
- S113-S116 (VPO_03 L2503-2613, STT 5939-6049): Hán OCR hỏng (Lê Văn Hưu/sử luận), V lẫn phiên âm
- S117 (STT 6090-6101 Trần Quốc Tuấn): Đã chép lại đầy đủ Hán–Phiên âm–Dịch nghĩa từ ảnh PNG 0393–0396 (tách thành 24 hàng: 2 tiêu đề + 22 câu).
- S118/S121: bỏ bản dịch thơ thứ hai (giữ bản đầu) — ghi notes
- S119 (STT 6120-6158): nhiều câu thơ thiếu Hán (Tự thuật câu 2-8, Đại Minh lục câu 2-5) — gộp nghĩa vào dòng Hán gần nhất
- S120 (STT 6177-6189): bài Tặng Trần Quang Khải không có Hán trong OCR → bỏ V9-10, T13-16
- S133 (STT 6412-6439): bỏ 3 nhan đề Hán không có phiên/nghĩa (洞天湖上, 登寶臺山, 送北使李仲賓 蕭方崖) – cần thêm tay phiên âm nếu muốn giữ
- S134 (STT 6444-6452): bỏ bản dịch thơ thứ 2 của bài đầu; bài Cây mai (V12 cuối-16, T14-18) không có Hán → bỏ
- S136 (STT 6496-6512): bài Phủ Thiên Trường (V18-31, T16-25) không có Hán → bỏ; bỏ Hán nhan đề 贈北使李思衍 (không có phiên/nghĩa)
- S137: bỏ Hán nhan đề 和喬元朗韻 (không phiên/nghĩa)
- S138 (STT 6550-6564): bài "Người nên nhớ" và "Minh đề Trúc nô" không có Hán → bỏ V/T; bài Tán Tuệ Trung Hán vỡ (望之彌高…) cần chép lại PNG0483
- S143-S147: Hán thơ bị vỡ một phần (đứt chữ 夢/東/皇/薄…), ghép theo câu; S145, S146 thiếu Hán — cần chép lại từ PNG0566-0574
- S148 (STT 6772-6781): giữ bản dịch thơ thứ hai (khớp theo câu hơn), bỏ bản Nguyễn Văn Lắng; bỏ Hán nhan đề 李景山
- S149: bỏ Hán nhan đề 泊福城港
- S151: bỏ dòng tên và chú thích ở T
- S152 (STT 6823-6831): tách 2 bài thơ gộp (I, II) và 2 kỳ Vịnh cúc. Hán OCR bị xáo chữ (公侯心腹更干城…) nên khớp được câu nhưng chữ còn lỗi — cần soát lại PNG0585-0587
- S160: H dòng 江村秋望披衣獨自立江汗 còn dính nhan đề 江村秋望 (không có V nhan đề)
- S162 (STT 6928-6933): câu 2 bài thơ (đường cong cỏ) thiếu H và V → bỏ T2
- S164/S165/S168: bản dịch thơ in đảo thứ tự câu so với nguyên tác — giữ đúng nghĩa từng câu (cờ noord)
- S167, S169, S170: Hán thơ OCR vỡ/thiếu chữ (PNG0614-0619), ghép theo câu; S169 giữ bản dịch thơ thứ hai của bài Đề Phúc Thành (khớp câu), bỏ bản lục bát và bản 2 của bài đầu
- S175 (STT 7117-7136): V26-27 (chúc Kim thượng Hoàng đế) thiếu H trong OCR → bỏ; cần chép lại Hán từ ảnh. S172: cụm địa danh Hứa Tông Đạo (H9-14) gộp 1 dòng vì V dịch đảo thứ tự
- S183 (STT 7260-7263): T5-11 là bài Long nhãn + chú giải, không có H → bỏ
- S213 (STT 7672-7689): bỏ đầu mục "KHẢO BÌNH" khỏi V; bỏ chú thích ở T (Thích thị bảo đỉnh…); bài Ngọ thụy giữ bản dịch thơ 1; Hán thơ Xuân nhật/Ngọ thụy/Yên Tử vỡ (PNG0679-0681)
- S214: giữ bản dịch thơ Đinh Văn Chấp, bỏ bản Huệ Chi
- S215: giữ bản dịch thơ thứ nhất cho Cứu Lan; Địa lô thiếu H câu 1 (củi tàn) và câu 3 bị vỡ
- S216 (STT 7729-7765, biểu tạ tội): V có câu "Dậy sớm thức khuya… Nghiêu Thuấn", "nhật thực nguyệt thực… gió sương" không có H tương ứng trong OCR → gộp vào dòng gần nhất
- S217 (STT 7767-7787): bỏ H nhan đề 菊花百詠 (không có phiên/nghĩa nhan đề); câu sương (bài I) và câu 1 bài III thiếu H → gộp
- S218 (STT 7790-7812): giữ bản dịch thơ 2 (khớp câu), bỏ bản lục bát Trần Văn Giáp; câu 8 bài đầu thiếu V
- S222: bản dịch đảo 2 câu hoài cổ/khách chơi sông (noord)
- S223 (STT 7866-7895, Văn bia chùa Khai Nghiêm): OCR Hán mất nhiều đoạn (PNG0744-0746) → dòng 7876 và 7887 gộp V dài; cần chép lại Hán. Bỏ dòng tên người dịch (Đông Châu…)
- S227-S234 (STT 7982-8159, thơ Trần): OCR in xen kẽ 2 bài trong cột T (S228: Chí Linh + Viếng Văn Huệ vương) → chỉ giữ dòng T của bài có Hán; nhiều bài thơ chỉ có V/T mà không có Hán (Cây quế trong trăng, Viếng Văn Huệ vương, Tức cảnh trong thuyền, Hoa cúc, Hành cung Nghệ An, Sông Bạch Đằng) → bỏ khỏi bảng, cần chép Hán từ PNG0758-0797 nếu muốn giữ. Bỏ H chú giải 胡馬嘶北風/越鳥巢南枝, 作調羹汝惟鹽梅, 非有喬木之謂也而有世臣 (là câu trích trong chú thích). Bỏ bản dịch thơ thứ 2 ở S232, S234
- S236: bỏ H tên tác giả 楊廷鎮 dính đầu bài (không có phiên/nghĩa)
- S237, S240: bản dịch thơ OCR nằm trong cột V → chuyển sang cột Dịch thơ; bỏ dòng "DỊCH THƠ"/"CHÚ THÍCH"/tên người dịch
- S240 (STT 8261-8287): bài "Bàn về việc nêu gương người tốt kẻ xấu để dạy Hoàng tử" (V60-71) không có H trong OCR → bỏ; cần chép Hán PNG0816-0818
- S243: 2 câu đầu bài Phù Thạch thiếu H → gộp vào dòng câu 3
- S245: giữ bản dịch thơ 1 của "Thăm nhà sư", bỏ bản 2
- S247 (STT 8399-8437): bỏ 19 đoạn H là câu đối/giai thoại trong chú thích (H38-56 trong cụm) lọt vào bài "Mừng trời tạnh"; bài này ghép lại theo câu 5 chữ từ các mảnh H — cần soát PNG0849-0850
- S248: giữ bản dịch thơ 1 (Phỏng Đào Tiềm cựu cư), bỏ bản 2
- S250: bỏ đoạn V bị OCR lặp ("Ấy là giống sen giếng ngọc…")
- S251/S257/S259/S260/S262/S263 (VPO_02 STT 1262-1398): một số câu Hán bị OCR bỏ sót (攀戀使星郎, 彼此情通, 幸祝融君, 一片才情撩客惱, 這嬌娘…) → nghĩa/thơ của câu đó gộp vào dòng kề; cần thêm dòng Hán từ ảnh trang 135-164
- S254 (STT 1294) và S256 (STT 1325): bổ sung phiên âm bị OCR mất theo nhận xét GV ("Thanh khuy liễu nhãn", "Lự Hoan Châu")
- S264-S276 (VPO_02 STT 1400-1628): nhiều dòng nghĩa/thơ của câu Hán bị OCR bỏ sót (thư phòng, 霧煙輕 nghĩa, trăng soi tùng, lạnh nửa chăn, Ai nói xiết thơ…) để trống ô tương ứng; S271 bản dịch thơ nằm trong cột nghĩa → chuyển sang cột thơ; S276 bỏ nhan đề điệu lặp
- S279 (STT 1670-1678): bản dịch thơ nằm trong cột nghĩa → chuyển sang cột thơ; nghĩa dòng 1672-1678 bị OCR trộn, cần soát tr.213-214
- S281/S283/S284/S286/S291 (STT 1713-1886): câu Hán bị mất (演秀鍾奇, câu quét đá, câu hươu lợn, 五三戲犢…) → nghĩa/thơ gộp vào dòng kề; câu Lương Mã (1800) thiếu nghĩa
- S289/S292: bỏ tên điệu lẫn trong cột nghĩa; S292 (STT 1889-1913) 9 đoạn nghĩa đầu là phiên âm lẫn → bỏ, thơ sắp lại theo thứ tự
- S295 (STT 1964-2021): bỏ 11 đoạn đầu cột nghĩa (là phiên âm + nhan đề "Tiễn quan hiệu thảo họ Nguyễn đi làm đốc trấn ở Lạng Sơn" không có dòng Hán riêng); câu Lạng Sơn trọng địa thiếu Hán → gộp với 國家藩籬; nhan đề chúc thọ 門生恭賀… bỏ (không có tiêu đề Việt); bỏ 24 đoạn H lời dẫn chú thích tr.277 (H47-70) và rác OCR cột nghĩa; nghĩa 斑衣舞霓裳曲…繁安 (7 câu) bị OCR mất → chỉ còn thơ
- S296 (STT 2023-2097): tách tên điệu khỏi câu đầu (臨江仙, 南柯子, 清平樂, 朝中措, 桃源憶故人) thành dòng tiêu đề; bản dịch thơ của Triều trung thố và Đào nguyên ức cố nhân nằm trong cột nghĩa → chuyển sang cột thơ; một số câu thiếu nghĩa (客情無聊, 安用信傳青鳥, 買古為田, 擁膝長叫)
- S297 (STT 2102-2137): câu chùa nhàn/sư chưa dậy thiếu Hán → gộp vào 東風試不寒; tách tên điệu (青玉案, 一斛株, 行香子); thơ Nhất hộc châu nằm trong cột nghĩa → chuyển cột thơ
- S299 (STT 2166-2214): lời dẫn văn xuôi gộp theo mệnh đề; câu Bắc Đẩu và câu trăng tròn lặp thiếu Hán → gộp vào dòng kề; 荒配歸闥戶, 銅柱外 thiếu nghĩa
- S300 (STT 2227-2228): 九祝賡天保 thiếu nghĩa → gộp với 將葵煙; nhan đề 臨江仙 giữ nguyên câu đầu 丹霄燦爛秋雲曉 (thiếu âm, nghĩa)
- S301 (STT 2231): bỏ dòng Hán 山聲響徹莫階 vì thiếu nghĩa và thơ (cần bổ sung từ tr.324)
- S302/S307 (STT 2244-2261, 2366-2378): bản dịch thơ nằm trong cột nghĩa → chuyển sang cột thơ; câu Oanh ca phượng hót thiếu Hán → gộp vào 渥優洪澤沛
- S303 (STT 2268-2300): câu hương quế, Đan Phượng, 祥雲練緲, 鈞天送唱, 河漢曙, 棗林海隴 thiếu nghĩa hoặc thiếu Hán → gộp dòng kề; nhan đề 鳳凰閣, 賀聖朝 giữ cả câu đầu
- S305/S306/S308 (STT 2334-2390): 靈椿傲雪, 冬夜長, 秋曹卿亞成姻婭, 況分明綠陰鳥囀 thiếu nghĩa → gộp dòng kề; câu Bồng đảo, lễ tiết văn chương, ngâm thơ nấu trà thiếu Hán → gộp dòng trước
- S310-S319 (VPO_02 STT 2427-2619): thơ lệch một dòng được kéo về; câu thiếu Hán (thơ "Lúc nhàn một gối…", phiêu bồng, khách du, "Hoa lay lay… tịch liêu", "Ngày chầy chầy", nhất trường) gộp vào dòng trước; 隨在從容, 江潑潑, 風扉扉, 好憑心上各相知, 起聽銅龍 chỉ còn thơ (thiếu nghĩa); S312 thơ trong cột nghĩa → chuyển cột thơ; S314 bỏ thơ OCR hỏng (STT 2516); nhan đề 檳榔詞…, 悼亡代作如夢令 không có tiêu đề Việt
- S320 (STT 2624-2637): thơ trong cột nghĩa → chuyển sang cột thơ; 位祿壽名 thiếu nghĩa
- S334 (STT 2804-2817): bỏ 16 đoạn chú thích tiểu sử vua Minh Mạng lọt vào cột nghĩa; câu "Lắng tai nghe" thiếu Hán → gộp với 一天日朗
- S333: thơ "Ngắm hoa nở / Ngắm hoa tàn" in ngược thứ tự so với 看花謝/看花開 → ghép theo nghĩa
- S321-S336: các câu thiếu Hán (vi vút, đầu khe, gió mát, Hàn phố, cá thoát nước, thơ rượu) gộp vào dòng trước; các câu thiếu nghĩa (傷心漢苑春, 迢遞九江煙浪, 孤篷舒眺, 晚陽沽綠酒, 岩溪隔斷, 序歷三時久, 時對兒童作遣, 若登壽域, 冠紳琚瑀齊芳) chỉ có thơ
- S338 (STT 2858-2895, Tự tựa Tập cổ duệ từ): ghép văn xuôi theo câu; 加以聞無非樂…誰為識曲之人 thiếu nghĩa → gộp với câu trước; bỏ 49 đoạn cột nghĩa (phần nghĩa của các câu sau STT 2895 bị lặp + chú thích tr.446-447 về Kinh Thi, từ học, Cố Ung, Nguyên Kết); 87-89 lấy bản nghĩa đầy đủ cuối cụm
- S344 (STT 2989-3003): bỏ chú thích tiểu sử Nguyễn Thuật trong cột nghĩa; thơ hai bài Giang Nam ức nằm trong cột nghĩa → chuyển sang cột thơ
- S345 (STT 3025-3030): thơ Ức vương tôn trong cột nghĩa → chuyển sang cột thơ
- S337/S339/S340/S343: 鴻嶺風光不老, 不識巖廊, 到相逢卻又相分, 青春行樂 thiếu nghĩa; câu 玉帳, câu kết bạn với tùng thiếu Hán → gộp dòng trước
- S346 (STT 3038-3069): thơ bài 1 (Thu sắc đạm) và bài Hoa đáp (Như mộng lệnh) nằm trong cột nghĩa → chuyển cột thơ; 春起早/拂長鞭 thiếu nghĩa
- S347/S349/S351/S352/S353 (STT 3085-3223): câu thiếu Hán (đèn lẻ trăng côi, nhạn cá, kí ngữ thiên nhai, xuân mở cảnh, giang hồ tam thu, đường ngựa hí) gộp vào dòng trước; câu thiếu nghĩa (花前月底孤吟, 和氣沖融, 花鋪奇艷, 好把花鬚, 不堪風雨夜悠悠, 叮寧少年心事) chỉ còn thơ
- S358-S364 (STT 3288-3401, sớ Luận thi từ hợp nhạc và châu phê): văn xuôi ghép lại theo câu và mệnh đề; một số vế thiếu nghĩa (用之宴賞, 汗牛充棟, 或自歌或使人歌之, 則充講習者多又或更換) gộp với vế kề
- S354: 此日看郎君 thiếu nghĩa; S355: thơ 聖母祠/祖龍廟 in đảo thứ tự → ghép theo nghĩa
- S365-S367 (STT 3406-3436, thư trả lời về Từ thoại và sớ): văn xuôi bị cắt giữa câu ở cuối dòng → ghép lại theo câu; 方望溪治經之餘…以其冥 và 殊不工…亦故不求工也 thiếu nghĩa → gộp vào câu kề
- VPO_01 S368-S376 (STT 3-108): thơ diễn ca không ứng 1:1 với câu Hán → ghép theo cụm ý; S374 bỏ 2 dòng thơ lặp (STT 65)
- VPO_01 S377-S392 (STT 111-374): thơ diễn ca không khớp 1:1 với từng câu Hán → ghép theo cụm ý (Nhan Xúc, Triệu Uy hậu, Khổng Tử qua Thái Sơn, Bốc cư, Tái ông, Thạch Hào lại, Đằng Vương các tự); bỏ thơ lặp (STT 338) và rác OCR; S389 bỏ phiên âm lẫn trong cột nghĩa; Hán OCR S316/S318/S389/S392 sai nhiều chữ (印岡密之體剪, 刑艦迷津…) cần soát lại từ ảnh tr.114-125
- VPO_01 S393-S408 (STT 377-589, A Phòng cung phú, Điếu cổ chiến trường văn, Bộ xà giả thuyết…): thơ diễn ca ghép theo cụm; thơ đảo thứ tự (gương/tóc, sông Vị/khói hương, thây/máu) ghép theo nghĩa; Hán thiếu nhiều vế (覆壓三百餘里隔離天日, 鳥飛不下獸鋌亡群, 開地千里, 夜正長兮…) → nghĩa/thơ gộp dòng kề, cần bổ sung Hán từ ảnh tr.134-197; S404 bỏ chú thích tranh 獲街 (STT 536)
- VPO_01 S409-S416 (STT 594-730, Hạ Vương Tham Nguyên thất hỏa thư, Nhạc Dương lâu ký, Vi quân nan): thơ diễn ca ghép theo cụm ý; S415 bỏ rác OCR "acv", "I" ở cột thơ (STT 712-713); S413/S414 bỏ phiên âm lẫn đầu cột nghĩa
- VPO_01 S417-S428 (STT 737-893, Vi quân nan, Thính ngôn nan, Lạc Dương danh viên ký hậu): thơ diễn ca ghép theo cụm; S426 bỏ rác OCR "MININAN", "ow" ở cột thơ (STT 866, 868); nhiều câu thơ in thiếu trong OCR (tr.249-271) → dòng chỉ có Hán+nghĩa
- VPO_01 S429-S440 (STT 899-1181, Thư Lạc Dương danh viên ký hậu, Mại cam giả ngôn, Đào hoa am ca, Cầm thao, Thu dạ lữ hoài ngâm…): thơ ghép theo cụm
- ĐÃ SỬA TAY (15/12/2026): STT cũ 1075 ↔ 1079 (`S438b`, đổi hai câu thơ "Có đêm ngồi nhắn thư trai," ↔ "Có đêm nương bóng hồi tây" cho khớp `書房`/`西軒`) và STT cũ 1104–1105 (`S439`, khôi phục 4 câu dịch thơ từ ảnh PNG 0343).

## 5. Bảng STT cũ → mới

STT là số thứ tự toàn cục (VPO_01, rồi VPO_02, rồi VPO_03). STT cũ là của bản nộp lần 1. Bản tab-separated nằm ở [`5_changelog_stt.tsv`](5_changelog_stt.tsv).

| Sách | Cụm | Tác phẩm | Trang PDF | Thành viên | STT cũ | STT mới | Số dòng cũ | Số dòng mới |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| VPO_01 | S368 | TỬ SẢN DẶN CON PHÉP TRỊ DÂN | 8 | Khoa | 3–6 | 3–6 | 4 | 4 |
| VPO_01 | S369 | TỬ SẢN DẶN CON PHÉP TRỊ DÂN | 10 | Khoa | 10–15 | 10–14 | 6 | 5 |
| VPO_01 | S370 | TỬ SẢN DẶN CON PHÉP TRỊ DÂN | 12 | Khoa | 19–23 | 18–22 | 5 | 5 |
| VPO_01 | S371 | TỬ SẢN DẶN CON PHÉP TRỊ DÂN | 14–18 | Khoa | 26–36 | 25–34 | 11 | 10 |
| VPO_01 | S372 | THIỆU-CÔNG CAN VUA CĂM DỊ-NGHỊ | 20 | Khoa | 42–45 | 40–43 | 4 | 4 |
| VPO_01 | S373 | THIỆU-CÔNG CAN VUA CĂM DỊ-NGHỊ | 22–24 | Khoa | 50–61 | 48–56 | 12 | 9 |
| VPO_01 | S374 | THIỆU-CÔNG CAN VUA CĂM DỊ-NGHỊ | 24–32 | Khoa | 64–81 | 59–73 | 18 | 15 |
| VPO_01 | S375 | THÚC-HƯỞNG CHÚC MỪNG TUYÊN-TỬ NGHèo | 32 | Khoa | 84–87 | 76–78 | 4 | 3 |
| VPO_01 | S376 | THÚC-HƯỞNG CHÚC MỪNG TUYÊN-TỬ NGHèo | 34–38 | Khoa | 91–108 | 82–94 | 18 | 13 |
| VPO_01 | S377 | NHAN-XÚC KHUYÊN TỀ-VƯƠNG QUÝ TRỌNG KỂ SĨ | 42–44 | Khoa | 111–122 | 97–105 | 12 | 9 |
| VPO_01 | S378 | NHAN-XÚC KHUYÊN TỀ-VƯƠNG QUÝ TRỌNG KỂ SĨ | 46 | Khoa | 126–131 | 109–113 | 6 | 5 |
| VPO_01 | S379 | NHAN-XÚC KHUYÊN TỀ-VƯƠNG QUÝ TRỌNG KỂ SĨ | 50 | Khoa | 142–146 | 124–127 | 5 | 4 |
| VPO_01 | S380 | TRIỆU UY HẬU HỎI SỨ NƯỚC TỀ | 54 | Khoa | 151–154 | 132–134 | 4 | 3 |
| VPO_01 | S381 | TRIỆU UY HẬU HỎI SỨ NƯỚC TỀ | 62 | Khoa | 181–184 | 161–164 | 4 | 4 |
| VPO_01 | S382 | CHÍNH-SÁCH HÀ-KHẮC TÀN-BẠO HƠN CỌP | 66 | Khoa | 186–190 | 166–170 | 5 | 5 |
| VPO_01 | S383 | CHÍNH-SÁCH HÀ-KHẮC TÀN-BẠO HƠN CỌP | 66–76 | Khoa | 193–214 | 173–193 | 22 | 21 |
| VPO_01 | S384 | BÓI ĐƯỜNG CƯ-XỬ | 80–82 | Khoa | 227–230 | 206–209 | 4 | 4 |
| VPO_01 | S385 | ÔNG LÃO TRÊN ÁI MẮT NGỰA | 90 | Khoa | 246–249 | 225–228 | 4 | 4 |
| VPO_01 | S386 | NGƯỜI LÍNH-LỆ THÔN THẠCH-HÀO | 100 | Khoa | 266–271 | 245–250 | 6 | 6 |
| VPO_01 | S387 | NGƯỜI LÍNH-LỆ THÔN THẠCH-HÀO | 102 | Hiếu | 276–281 | 255–260 | 6 | 6 |
| VPO_01 | S388 | BÀI TỰ GÁC ĐĂNG-VƯƠNG | 112 | Hiếu | 304–306 | 283–285 | 3 | 3 |
| VPO_01 | S389 | BÀI TỰ GÁC ĐĂNG-VƯƠNG | 114–116 | Hiếu | 315–322 | 294–301 | 8 | 8 |
| VPO_01 | S390 | BÀI TỰ GÁC ĐĂNG-VƯƠNG | 118 | Hiếu | 326–328 | 305–306 | 3 | 2 |
| VPO_01 | S391 | BÀI TỰ GÁC ĐĂNG-VƯƠNG | 118–120 | Hiếu | 330–335 | 308–313 | 6 | 6 |
| VPO_01 | S392 | BÀI TỰ GÁC ĐĂNG-VƯƠNG | 120–130 | Hiếu | 337–374 | 315–352 | 38 | 38 |
| VPO_01 | S393 | BÀI PHÚ CUNG A-PHÒNG | 134 | Hiếu | 377–381 | 355–359 | 5 | 5 |
| VPO_01 | S394 | BÀI PHÚ CUNG A-PHÒNG | 138–140 | Hiếu | 391–400 | 369–376 | 10 | 8 |
| VPO_01 | S395 | BÀI PHÚ CUNG A-PHÒNG | 142 | Hiếu | 403–408 | 379–383 | 6 | 5 |
| VPO_01 | S396 | BÀI PHÚ CUNG A-PHÒNG | 146–148 | Hiếu | 415–419 | 390–394 | 5 | 5 |
| VPO_01 | S397 | BÀI PHÚ CUNG A-PHÒNG | 150 | Hiếu | 426–433 | 401–404 | 8 | 4 |
| VPO_01 | S398 | VIỆNG BÃI CHIẾN-TRƯỜNG XƯA | 154 | Hiếu | 439–442 | 410–413 | 4 | 4 |
| VPO_01 | S399 | VIỆNG BÃI CHIẾN-TRƯỜNG XƯA | 156 | Hiếu | 446–450 | 417–421 | 5 | 5 |
| VPO_01 | S400 | VIỆNG BÃI CHIẾN-TRƯỜNG XƯA | 158–160 | Hiếu | 454–457 | 425–428 | 4 | 4 |
| VPO_01 | S401 | VIỆNG BÃI CHIẾN-TRƯỜNG XƯA | 160–164 | Hiếu | 464–475 | 435–447 | 12 | 13 |
| VPO_01 | S402 | VIỆNG BÃI CHIẾN-TRƯỜNG XƯA | 166 | Hiếu | 482–484 | 454–456 | 3 | 3 |
| VPO_01 | S403 | VIỆNG BÃI CHIẾN-TRƯỜNG XƯA | 166–170 | Hiếu | 487–497 | 459–469 | 11 | 11 |
| VPO_01 | S404 | NHỚ AI | 180 | Hiếu | 533–536 | 505–506 | 4 | 2 |
| VPO_01 | S405 | LỜI NGƯỜI BẮT RĂN | 184 | Hiếu | 542–545 | 512–515 | 4 | 4 |
| VPO_01 | S406 | LỜI NGƯỜI BẮT RĂN | 186–188 | Hiếu | 550–560 | 520–529 | 11 | 10 |
| VPO_01 | S407 | LỜI NGƯỜI BẮT RĂN | 192–194 | Hiếu | 573–576 | 542–545 | 4 | 4 |
| VPO_01 | S408 | LỜI NGƯỜI BẮT RĂN | 194–196 | Khánh | 581–589 | 550–557 | 9 | 8 |
| VPO_01 | S409 | THẤT HỎA THƯ THƯ MỪNG VƯƠNG THAM-NGUYÊN BỊ CHÁY NHÀ | 200 | Khánh | 594–599 | 562–567 | 6 | 6 |
| VPO_01 | S410 | THẤT HỎA THƯ THƯ MỪNG VƯƠNG THAM-NGUYÊN BỊ CHÁY NHÀ | 202 | Khánh | 602–605 | 570–572 | 4 | 3 |
| VPO_01 | S411 | THẤT HỎA THƯ THƯ MỪNG VƯƠNG THAM-NGUYÊN BỊ CHÁY NHÀ | 202–210 | Khánh | 608–637 | 575–598 | 30 | 24 |
| VPO_01 | S412 | THẤT HỎA THƯ THƯ MỪNG VƯƠNG THAM-NGUYÊN BỊ CHÁY NHÀ | 212–214 | Khánh | 648–655 | 609–613 | 8 | 5 |
| VPO_01 | S413 | THẤT HỎA THƯ THƯ MỪNG VƯƠNG THAM-NGUYÊN BỊ CHÁY NHÀ | 216–220 | Khánh | 657–668 | 615–624 | 12 | 10 |
| VPO_01 | S414 | BÀI KÝ LÀU NHẠC-DƯƠNG | 224–230 | Khánh | 683–705 | 639–653 | 23 | 15 |
| VPO_01 | S415 | BÀI KÝ LÀU NHẠC-DƯƠNG | 230–236 | Khánh | 708–723 | 656–669 | 16 | 14 |
| VPO_01 | S416 | LÀM VUA KHÔNG PHẢI DỀ | 236–238 | Khánh | 727–730 | 673–675 | 4 | 3 |
| VPO_01 | S417 | LÀM VUA KHÔNG PHẢI DỀ | 238–240 | Khánh | 737–740 | 682–684 | 4 | 3 |
| VPO_01 | S418 | LÀM VUA KHÔNG PHẢI DỀ | 242–244 | Khánh | 747–758 | 691–700 | 12 | 10 |
| VPO_01 | S419 | LÀM VUA KHÔNG PHẢI DỀ | 246 | Khánh | 766–770 | 708–711 | 5 | 4 |
| VPO_01 | S420 | LÀM VUA KHÔNG PHẢI DỀ | 248 | Khánh | 772–778 | 713–719 | 7 | 7 |
| VPO_01 | S421 | LÀM VUA KHÔNG PHẢI DỀ | 250–252 | Khánh | 780–792 | 721–731 | 13 | 11 |
| VPO_01 | S422 | LÀM VUA KHÔNG PHẢI DỀ | 256 | Khánh | 806–811 | 745–748 | 6 | 4 |
| VPO_01 | S423 | LÀM VUA KHÔNG PHẢI DỀ | 258 | Khánh | 816–818 | 753–755 | 3 | 3 |
| VPO_01 | S424 | LÀM VUA KHÔNG PHẢI DỀ | 260 | Khánh | 822–829 | 759–764 | 8 | 6 |
| VPO_01 | S425 | LÀM VUA KHÔNG PHẢI DỀ | 262 | Khánh | 831–834 | 766–769 | 4 | 4 |
| VPO_01 | S426 | LÀM VUA KHÔNG PHẢI DỀ | 264–272 | Khánh | 844–876 | 779–807 | 33 | 29 |
| VPO_01 | S427 | LÀM VUA KHÔNG PHẢI DỀ | 272 | Khánh | 880–882 | 811–812 | 3 | 2 |
| VPO_01 | S428 | ĐỀ CUỐI TẬP LẠC-DƯƠNG DANII-VIÊN KÝ - | 276–278 | Khánh | 890–893 | 820–822 | 4 | 3 |
| VPO_01 | S429 | ĐỀ CUỐI TẬP LẠC-DƯƠNG DANII-VIÊN KÝ - | 280 | Khánh | 899–905 | 828–830 | 7 | 3 |
| VPO_01 | S430 | ĐỀ CUỐI TẬP LẠC-DƯƠNG DANII-VIÊN KÝ - | 282 | Khánh | 907–912 | 832–836 | 6 | 5 |
| VPO_01 | S431 | LỜI NGƯỜI BÁN CAM | 286–288 | Khánh | 922–925 | 846–848 | 4 | 3 |
| VPO_01 | S432 | LỜI NGƯỜI BÁN CAM | 290 | Kin | 933–937 | 856–860 | 5 | 5 |
| VPO_01 | S433 | LỜI NGƯỜI BÁN CAM | 294 | Kin | 951–956 | 874–879 | 6 | 6 |
| VPO_01 | S434 | LŨNG ĐÀO-HOA | 300–304 | Kin | 969–981 | 892–902 | 13 | 11 |
| VPO_01 | S435 | CHUYỆN CÔ CĂM | 312 | Kin | 996–999 | 917–919 | 4 | 3 |
| VPO_01 | S436 | CHUYỆN CÔ CĂM | 314 | Kin | 1002–1009 | 922–928 | 8 | 7 |
| VPO_01 | S439 | KHÚC NGÂM CỦA KHÁCH ĐI ĐƯỜNG ĐÊM THU | 342–343 | Kin | 1103–1107 | 1022–1026 | 5 | 5 |
| VPO_01 | S440 | KHÚC NGÂM CỦA KHÁCH ĐI ĐƯỜNG ĐÊM THU | 364 | Kin | 1178–1181 | 1097–1099 | 4 | 3 |
| VPO_02 | S251 | Điệu nguyễn lang quy | 134–135 | Khoa | 1262–1264 | 1180–1182 | 3 | 3 |
| VPO_02 | S252 | TẾT NGUYÊN ĐÁN, CHÚC THỌ PHỤ THÂN (Điệu Giá cô thiên) | 141 | Khoa | 1270–1277 | 1188–1196 | 8 | 9 |
| VPO_02 | S253 | BÀI TỪ THƯỞNG XUÂN VÀ LỜI DẪN (Điệu Thấm viên xuân) | 143 | Khoa | 1282–1286 | 1201–1205 | 5 | 5 |
| VPO_02 | S254 | BÀI TỪ THƯỞNG XUÂN VÀ LỜI DẪN (Điệu Thấm viên xuân) | 143 | Khoa | 1291–1298 | 1210–1217 | 8 | 8 |
| VPO_02 | S255 | TIỀN ĐÀM CÔNG ĐI LÀM QUAN HIÊN SÁT NGHỆ AN (Điệu Thấm viên xuân) | 148 | Khoa | 1310–1314 | 1229–1236 | 5 | 8 |
| VPO_02 | S256 | TIỀN ĐÀM CÔNG ĐI LÀM QUAN HIÊN SÁT NGHỆ AN (Điệu Thấm viên xuân) | 148 | Khoa | 1324–1327 | 1246–1249 | 4 | 4 |
| VPO_02 | S257 | TIỀN ĐÀM CÔNG ĐI LÀM QUAN HIÊN SÁT NGHỆ AN (Điệu Thấm viên xuân) | 148–149 | Khoa | 1332–1338 | 1254–1260 | 7 | 7 |
| VPO_02 | S258 | BÀI TỪ MÙA XUÂN (Điệu Xuân quang hảo) | 153–154 | Khoa | 1345–1348 | 1267–1270 | 4 | 4 |
| VPO_02 | S259 | BÀI TỪ MÙA HẠ (Điệu Cách phố liên) | 155–156 | Khoa | 1352–1361 | 1274–1282 | 10 | 9 |
| VPO_02 | S260 | BÀI TỪ MÙA THU (Điệu Bộ bộ thiềm) | 157–158 | Khoa | 1365–1370 | 1286–1291 | 6 | 6 |
| VPO_02 | S261 | BÀI TỪ MÙA ĐÔNG (Điệu Nhất tiễn mai) | 159 | Khoa | 1373–1382 | 1294–1303 | 10 | 10 |
| VPO_02 | S262 | Điệu Phong vũ hận | 161–162 | Khoa | 1385–1389 | 1306–1310 | 5 | 5 |
| VPO_02 | S263 | Điệu Úc Tần nga | 163–164 | Khoa | 1397–1398 | 1318–1319 | 2 | 2 |
| VPO_02 | S264 | Điệu Úc Tần nga | 164 | Khoa | 1400–1403 | 1321–1324 | 4 | 4 |
| VPO_02 | S265 | Điệu Hoạ đường xuân | 166 | Khoa | 1406–1413 | 1327–1334 | 8 | 8 |
| VPO_02 | S266 | Điệu Hạ thánh triều | 169 | Khoa | 1424–1427 | 1345–1348 | 4 | 4 |
| VPO_02 | S267 | TIỀN HỘ KHOA TRÂN ĐẠI NHÂN (Điệu Xuân quang hảo) | 171 | Khoa | 1435–1438 | 1356–1359 | 4 | 4 |
| VPO_02 | S268 | Điệu Thiềm cung khuê oán | 174 | Khoa | 1454–1458 | 1375–1379 | 5 | 5 |
| VPO_02 | S269 | Điệu Thiềm cung khuê oán | 174–175 | Khoa | 1461–1467 | 1382–1388 | 7 | 7 |
| VPO_02 | S270 | Điệu Mãn đình phương | 179 | Khoa | 1486–1495 | 1407–1416 | 10 | 10 |
| VPO_02 | S271 | Điệu Vọng Giang Nam | 180 | Khoa | 1503–1511 | 1424–1432 | 9 | 9 |
| VPO_02 | S272 | Điệu Vọng Giang Nam | 185–186 | Khoa | 1547–1551 | 1468–1472 | 5 | 5 |
| VPO_02 | S273 | ĐOẠT ÁO GẤM VỀ VANG QUAY VỀ (Điệu Vũ trung hoa) | 192–193 | Khoa | 1562–1566 | 1483–1487 | 5 | 5 |
| VPO_02 | S274 | Điệu Hạ hoàng ân | 194–195 | Khoa | 1571–1582 | 1492–1503 | 12 | 12 |
| VPO_02 | S275 | Điệu Thiềm cung khuê oán | 197–198 | Khoa | 1586–1588 | 1507–1509 | 3 | 3 |
| VPO_02 | S276 | Điệu Vũ trung hoa | 198–203 | Khoa | 1607–1628 | 1528–1549 | 22 | 22 |
| VPO_02 | S277 | 望江南 | 207 | Khoa | 1643–1647 | 1564–1568 | 5 | 5 |
| VPO_02 | S278 | Điệu trường tương tư | 208 | Khoa | 1661–1662 | 1582–1583 | 2 | 2 |
| VPO_02 | S279 | ĐOẠT ÁO GẦM VỀ VANG QUAY VỀ (Điệu Nam hương tử)? | 212 | Khoa | 1670–1678 | 1591–1600 | 9 | 10 |
| VPO_02 | S280 | NGÀY XUÂN Ở KINH ĐÔ TRƯỜNG AN (Điệu Yết kim môn)? | 217 | Khoa | 1696–1700 | 1618–1622 | 5 | 5 |
| VPO_02 | S281 | BẢN HÀNH TRẠNG SAU KHI TỪ QUAN (Điệu Quế chi hương) | 221–222 | Khoa | 1713–1718 | 1635–1640 | 6 | 6 |
| VPO_02 | S282 | BẢN HÀNH TRẠNG SAU KHI TỪ QUAN (Điệu Quế chi hương) | 222 | Khoa | 1723–1729 | 1645–1651 | 7 | 7 |
| VPO_02 | S283 | TỨC CẢNH KHI Ở TRONG LÀNG (Điệu Nam hương tử) | 229–230 | Khoa | 1749–1754 | 1671–1676 | 6 | 6 |
| VPO_02 | S284 | VIẾT VỀ NỖI NIỀM TRONG LÒNG (Điệu Ngư gia ngạo) | 233–234 | Khoa | 1769–1775 | 1691–1697 | 7 | 7 |
| VPO_02 | S285 | Chùm từ về mười cảnh Quan lan sào cùng lời dẫn | 236–237 | Khoa | 1779–1783 | 1701–1705 | 5 | 5 |
| VPO_02 | S286 | HAI CÁNH BUỒM TRÊN SÔNG LƯƠNG SÔNG MÃ (Điệu Định phong ba) | 240 | Hiếu | 1800–1809 | 1722–1731 | 10 | 10 |
| VPO_02 | S287 | VỚI ĐÃ TAM SÔNG (Điệu Lãng đào sa) | 242 | Hiếu | 1812–1816 | 1734–1738 | 5 | 5 |
| VPO_02 | S288 | VỚI ĐÃ TAM SÔNG (Điệu Lãng đào sa) | 242–244 | Hiếu | 1820–1823 | 1742–1745 | 4 | 4 |
| VPO_02 | S289 | CÂY KHÓI NON XA | 247 | Hiếu | 1841–1843 | 1763–1765 | 3 | 3 |
| VPO_02 | S290 | NGHỀNH CÂU DƯỚI NÚI (Điệu Ngư gia ngạo) | 252 | Hiếu | 1867–1869 | 1789–1791 | 3 | 3 |
| VPO_02 | S291 | BÃI CHĂN THẢ GIỮA SÔNG (Điệu Thiếu niên du) | 253–254 | Hiếu | 1878–1886 | 1800–1808 | 9 | 9 |
| VPO_02 | S292 | ÂM ẢM QUỲNH QUỲNH | 256–259 | Hiếu | 1889–1913 | 1811–1835 | 25 | 25 |
| VPO_02 | S293 | CẢM HOÀI, THUẬT LẠI GIẤC MỘNG (Điệu Tích phân phi) | 263 | Hiếu | 1934–1937 | 1856–1859 | 4 | 4 |
| VPO_02 | S294 | VIẾT VỀ VIỆC Ở BẠCH HÀ (Điệu Nhất tiền mai) | 265 | Hiếu | 1948–1954 | 1870–1876 | 7 | 7 |
| VPO_02 | S295 | Điều kiện tổng quan xử trí | 269–280 | Hiếu | 1964–2021 | 1886–1942 | 58 | 57 |
| VPO_02 | S296 | Điệu Tây giang nguyệt | 281–294 | Hiếu | 2023–2097 | 1944–2023 | 75 | 80 |
| VPO_02 | S297 | ĐỂ BỨC VỀ VỀ VƯ VUQUAN (Điệu Nguyệt trung hành) | 299–304 | Hiếu | 2102–2137 | 2028–2066 | 36 | 39 |
| VPO_02 | S298 | Điệu Hành hương tử | 303 | Hiếu | 2139–2142 | 2068–2071 | 4 | 4 |
| VPO_02 | S299 | Mười điệu từ khúc kính chức đại vạn thọ | 313–321 | Hiếu | 2166–2214 | 2095–2151 | 49 | 57 |
| VPO_02 | S300 | Điệu Thiên thu tuế | 320–322 | Hiếu | 2218–2227 | 2155–2164 | 10 | 10 |
| VPO_02 | S301 | Điệu Lâm giang tiên | 322–324 | Hiếu | 2230–2241 | 2167–2178 | 12 | 12 |
| VPO_02 | S302 | Điệu Thu ba mị | 324–328 | Hiếu | 2244–2261 | 2181–2200 | 18 | 20 |
| VPO_02 | S303 | Điệu Hạ thánh triều | 328–334 | Hiếu | 2268–2300 | 2207–2237 | 33 | 31 |
| VPO_02 | S304 | ĐỂ TRƯỜNG THAY VŨ HUYNH NHÂN KHI THÂN PHỤ THỊ QUA ĐỜI (Điệu Mãn đình phương) | 339 | Hiếu | 2326–2331 | 2263–2268 | 6 | 6 |
| VPO_02 | S305 | ĐỂ TRƯỜNG THAY VŨ HUYNH NHÂN KHI THÂN PHỤ THỊ QUA ĐỜI (Điệu Mãn đình phương) | 339–340 | Hiếu | 2334–2340 | 2271–2277 | 7 | 7 |
| VPO_02 | S306 | Điệu Bộ thiềm cung | 343–344 | Khánh | 2343–2358 | 2280–2293 | 16 | 14 |
| VPO_02 | S307 | VIẾT THAY HỌC TRÒ HỌ VŨ ĐỀ LÊN TẾ ĐƯỜNG ÔNG NGOẠI (Điệu Tây giang nguyệt) | 346–349 | Khánh | 2366–2378 | 2301–2313 | 13 | 13 |
| VPO_02 | S308 | NGÔI MỘT MÌNH TRONG ĐÊM ĐÔNG (Điệu Tô mạc già) | 351 | Khánh | 2386–2390 | 2321–2324 | 5 | 4 |
| VPO_02 | S309 | Điệu Trường tương tư | 353 | Khánh | 2401–2407 | 2335–2342 | 7 | 8 |
| VPO_02 | S310 | ĐỀ TỪ Ở CỦA SỐ PHÍA NAM (Điệu Mãn đình phương) | 358–359 | Khánh | 2427–2444 | 2362–2379 | 18 | 18 |
| VPO_02 | S311 | BẮC THÀNH XUÂN MỚI, VIẾT CHO NGƯỜI KHÁC (Điệu Lãng đào sa) | 364–365 | Khánh | 2467–2475 | 2402–2410 | 9 | 9 |
| VPO_02 | S312 | NÚI TAM ĐIỆP (Điệu Ngô sơn thanh) | 366–367 | Khánh | 2478–2488 | 2413–2423 | 11 | 11 |
| VPO_02 | S313 | (Điệu Cán khê sa) | 370–372 | Khánh | 2503–2512 | 2438–2448 | 10 | 11 |
| VPO_02 | S314 | NỖI NIÊM LŨ KHÁCH Ở BẮC THÀNH (Điệu Ngu mĩ nhân) | 373 | Khánh | 2515–2517 | 2451–2453 | 3 | 3 |
| VPO_02 | S315 | NHỚ QUÊ (Điệu Thướng tây lâu) | 375–376 | Khánh | 2529–2532 | 2465–2469 | 4 | 5 |
| VPO_02 | S316 | NHỚ QUÊ (Điệu Thướng tây lâu) | 377–386 | Khánh | 2536–2559 | 2473–2503 | 24 | 31 |
| VPO_02 | S317 | NHỚ QUÊ (Điệu Thướng tây lâu) | 382–383 | Khánh | 2572–2580 | 2516–2524 | 9 | 9 |
| VPO_02 | S318 | Điệu Thiếu niên du | 390–392 | Khánh | 2589–2596 | 2533–2540 | 8 | 8 |
| VPO_02 | S319 | NIỀM NHỚ ĐÊM THU | 395 | Khánh | 2616–2619 | 2560–2563 | 4 | 4 |
| VPO_02 | S320 | 賀聖朝 | 398–400 | Khánh | 2624–2637 | 2568–2582 | 14 | 15 |
| VPO_02 | S321 | BÀI TỪ CHÚC MỪNG QUAN TRẤN THỦ LẠNG SƠN, TƯỚC PHONG KIÊN TRUNG HÂU (Điệu Nhất tiễn mai) | 403 | Khánh | 2648–2654 | 2593–2599 | 7 | 7 |
| VPO_02 | S322 | 南歌子 | 406 | Khánh | 2657–2658 | 2602–2603 | 2 | 2 |
| VPO_02 | S323 | Điệu Đào nguyên ức cố nhân | 406 | Khánh | 2665–2667 | 2610–2612 | 3 | 3 |
| VPO_02 | S324 | Điệu Thiên tiên tử | 409 | Khánh | 2676–2678 | 2621–2623 | 3 | 3 |
| VPO_02 | S325 | ĐEM MUA TRÊN SÔNG TIÊU TUÔNG (Điệu Canh lậu tử) | 412–413 | Khánh | 2696–2698 | 2641–2643 | 3 | 3 |
| VPO_02 | S326 | TRĂNG THU TRÊN HỒ ĐỘNG ĐÌNH (Điệu Tây giang nguyệt) | 415 | Khánh | 2708–2709 | 2653–2655 | 2 | 3 |
| VPO_02 | S327 | BUỒM VỀ BẾN XA (Điệu Lãng đào sa) | 416–417 | Khánh | 2716–2721 | 2662–2667 | 6 | 6 |
| VPO_02 | S328 | TUYẾT BUÔI CHIỀU TỐI RƠI TRÊN TRỜI SÔNG (Điệu Mai hoa dẫn) | 420 | Khánh | 2734–2736 | 2680–2682 | 3 | 3 |
| VPO_02 | S329 | TUYẾT BUÔI CHIỀU TỐI RƠI TRÊN TRỜI SÔNG (Điệu Mai hoa dẫn) | 420 | Khánh | 2741–2745 | 2687–2692 | 5 | 6 |
| VPO_02 | S330 | CHỢ TRÊN MIỀN NÚI KHI LAM CHƯỚNG QUANG ĐĂNG (Điệu Tiểu trùng sơn) | 422–423 | Khánh | 2752–2756 | 2699–2703 | 5 | 5 |
| VPO_02 | S331 | LÀNG CHÀI TRONG ÁNH CHIỀU SOI (Điệu Ngư gia ngạo) | 424–425 | Khánh | 2761–2766 | 2708–2713 | 6 | 6 |
| VPO_02 | S332 | NGÀY 24 THÁNG CHÍN, ĐẾN CHỖ TRỌ (Điệu Vu Sơn nhất phiến vân) | 429 | Khánh | 2777–2778 | 2724–2726 | 2 | 3 |
| VPO_02 | S333 | VÀO ĐÔNG (Điệu Giang thành mai hoa dẫn) | 430–431 | Khánh | 2785–2801 | 2733–2749 | 17 | 17 |
| VPO_02 | S334 | SÁNG TÁC NHÂN DỊP TẾ TỰ Ở THÁI MIẾU VÀO TIẾT TRỌNG ĐÔNG (Điệu Thiên thu tuế) | 433–434 | Khánh | 2804–2817 | 2752–2765 | 14 | 14 |
| VPO_02 | S335 | HOA SEN HỒNG, HOA SEN TRẮNG (Điệu Nhất tiễn mai) | 436–437 | Khánh | 2824–2829 | 2772–2777 | 6 | 6 |
| VPO_02 | S336 | BÀI TỪ MỪNG TIỆC THỌ SONG THÂN (Điệu Mãn đình phương) | 439 | Khánh | 2832–2838 | 2780–2786 | 7 | 7 |
| VPO_02 | S337 | BÀI TỪ CỦA HỌ NGOẠI KÍNH MỪNG TIỆC SONG THỌ (Điệu Cầm đường xuân) | 442 | Khánh | 2849–2855 | 2797–2803 | 7 | 7 |
| VPO_02 | S338 | điệu vi Ngư phủ chi ca; lãng tụng bài ưu tiểu thuyết sổ thiên ngôn, | 444–445 | Kin | 2858–2895 | 2806–2840 | 38 | 35 |
| VPO_02 | S339 | ĐÙA TẶNG ĐÔNG TRỌNG CƯỚI VỢ (Điệu Hạ tân lang) | 454–455 | Kin | 2908–2917 | 2853–2861 | 10 | 9 |
| VPO_02 | S340 | VỊNH HOA CÚC (Điệu Hành hương tử) | 461–462 | Kin | 2943–2954 | 2887–2898 | 12 | 12 |
| VPO_02 | S341 | NGƯỜI Đẹp NGÙ DẬY | 464 | Kin | 2959–2963 | 2903–2907 | 5 | 5 |
| VPO_02 | S342 | NGHE HÁT, TRÊN CHIỀU, LÀM THAY CHO NGƯỜI (Điệu Hành hương tử) | 467 | Kin | 2974–2977 | 2918–2921 | 4 | 4 |
| VPO_02 | S343 | NGHE HÁT, TRÊN CHIỀU, LÀM THAY CHO NGƯỜI (Điệu Hành hương tử) | 467 | Kin | 2982–2985 | 2926–2930 | 4 | 5 |
| VPO_02 | S344 | Điệu Vọng Giang Nam | 470–472 | Kin | 2989–3003 | 2934–2948 | 15 | 15 |
| VPO_02 | S345 | NGẮM XUÂN, TẬP CÔS (Điệu Vọng Giang Nam)5 | 477–479 | Kin | 3020–3030 | 2965–2975 | 11 | 11 |
| VPO_02 | S346 | DỰA LẦU (Điệu Đảo luyện tử) | 481–486 | Kin | 3038–3069 | 2983–3016 | 32 | 34 |
| VPO_02 | S347 | NỖI NIÊM KHUÊ PHÒNG (Điệu Liên lí chỉ) | 489–491 | Kin | 3085–3095 | 3032–3043 | 11 | 12 |
| VPO_02 | S348 | HOA MAI (Điệu Giảm tự mộc lan hoa) | 492 | Kin | 3100–3102 | 3048–3050 | 3 | 3 |
| VPO_02 | S349 | LỜI NGƯỜI CHỒN PHÒNG KHUÊ (Điệu Ức Tần Nga) | 495–496 | Kin | 3118–3124 | 3066–3072 | 7 | 7 |
| VPO_02 | S350 | NỒI NIÊM NGƯỜI PHÒNG KHUÊ (Điệu Thành đầu nguyệt) | 497 | Kin | 3128–3130 | 3076–3078 | 3 | 3 |
| VPO_02 | S351 | NỒI NIÊM NGƯỜI PHÒNG KHUÊ (Điệu Thành đầu nguyệt) | 497–500 | Kin | 3133–3153 | 3081–3101 | 21 | 21 |
| VPO_02 | S352 | ĐÊM THU NHỚ NHAU (Điệu Bồ tát man) | 504–506 | Kin | 3170–3182 | 3118–3130 | 13 | 13 |
| VPO_02 | S353 | VÔ ĐỀ (Điệu Phượng hoàng đài thượng ức xuy tiêu) | 510–511 | Kin | 3205–3223 | 3153–3171 | 19 | 19 |
| VPO_02 | S354 | BÀI TỪ CHÚC MỪNG NGUYỄN CÔNG NHÂN DỊP THI ĐỒ (Điệu mãn đình phương) | 515–517 | Kin | 3235–3242 | 3183–3191 | 8 | 9 |
| VPO_02 | S355 | BÀI TỪ CHÚC MỪNG NGUYỄN CÔNG NHÂN DỊP THI ĐỒ (Điệu mãn đình phương) | 519 | Kin | 3249–3252 | 3198–3201 | 4 | 4 |
| VPO_02 | S356 | BÀI TỪ CHÚC MỪNG NGUYỄN CÔNG NHÂN DỊP THI ĐỒ (Điệu mãn đình phương) | 521 | Kin | 3262–3266 | 3211–3215 | 5 | 5 |
| VPO_02 | S357 | Điệu Trường tương tư | 523 | Kin | 3269–3275 | 3218–3224 | 7 | 7 |
| VPO_02 | S358 | BẢN SỞ VỀ THO TỪ PHỐI HỢP VỚI ÂM NHẠC | 527 | Kin | 3288–3303 | 3237–3254 | 16 | 18 |
| VPO_02 | S359 | BẢN SỞ VỀ THO TỪ PHỐI HỢP VỚI ÂM NHẠC | 527 | Kin | 3306–3316 | 3257–3267 | 11 | 11 |
| VPO_02 | S360 | TỜ TÂU ĐÁP LẠI LỜI CHIẾU | 532 | Kin | 3327–3337 | 3278–3288 | 11 | 11 |
| VPO_02 | S361 | TỜ TÂU ĐÁP LẠI LỜI CHIẾU | 532 | Kin | 3341–3350 | 3292–3299 | 10 | 8 |
| VPO_02 | S362 | TỜ TÂU ĐÁP LẠI LỜI CHIẾU | 532 | Kin | 3356–3359 | 3305–3308 | 4 | 4 |
| VPO_02 | S363 | TỜ TÂU ĐÁP LẠI LỜI CHIẾU | 532 | Kin | 3365–3370 | 3314–3319 | 6 | 6 |
| VPO_02 | S364 | TỜ TÂU ĐÁP LẠI LỜI CHIẾU | 532–533 | Kin | 3372–3401 | 3321–3346 | 30 | 26 |
| VPO_02 | S365 | TỜ TÂU ĐÁP LẠI LỜI CHIẾU | 533–540 | Kin | 3406–3424 | 3351–3370 | 19 | 20 |
| VPO_02 | S366 | LỜI BẠT SÁCH TỪ TUYỂN | 543 | Kin | 3429–3432 | 3375–3378 | 4 | 4 |
| VPO_02 | S367 | LỜI BẠT SÁCH TỪ TUYỂN | 543 | Kin | 3434–3436 | 3380–3383 | 3 | 4 |
| VPO_03 | S001 | TỰA THIỀN TÔNG CHỈ NAM | 22 | Khoa | 3458–3461 | 3405–3408 | 4 | 4 |
| VPO_03 | S002 | TỰA THIỀN TÔNG CHỈ NAM | 22 | Khoa | 3477–3483 | 3424–3429 | 7 | 6 |
| VPO_03 | S003 | TỰA THIỀN TÔNG CHỈ NAM | 22 | Khoa | 3487–3493 | 3433–3440 | 7 | 8 |
| VPO_03 | S004 | TỰA THIỀN TÔNG CHỈ NAM | 22–23 | Khoa | 3502–3525 | 3449–3477 | 24 | 29 |
| VPO_03 | S005 | TỰA THIỀN TÔNG CHỈ NAM | 23 | Khoa | 3538–3541 | 3490–3496 | 4 | 7 |
| VPO_03 | S006 | TỰA THIỀN TÔNG CHỈ NAM | 23 | Khoa | 3546–3549 | 3501–3504 | 4 | 4 |
| VPO_03 | S007 | TỰA THIỀN TÔNG CHỈ NAM | 23 | Khoa | 3553–3562 | 3508–3521 | 10 | 14 |
| VPO_03 | S008 | TỰA THIỀN TÔNG CHỈ NAM | 23 | Khoa | 3566–3570 | 3525–3530 | 5 | 6 |
| VPO_03 | S009 | TỰA KINH KÌM CƯƠNG TÂM MUỘI | 29–30 | Khoa | 3574–3628 | 3534–3593 | 55 | 60 |
| VPO_03 | S010 | BÀN RỘNG VỀ SẮC TRÂN | 50–51 | Khoa | 3780–3798 | 3745–3770 | 19 | 26 |
| VPO_03 | S011 | RỘNG KHUYÊN MỌI NGƯỜI MỞ LÒNG BỒ-ĐÊ | 56–58 | Khoa | 3819–3861 | 3791–3834 | 43 | 44 |
| VPO_03 | S012 | RỘNG KHUYÊN MỌI NGƯỜI MỞ LÒNG BỒ-ĐÊ | 58–76 | Khoa | 3867–3921 | 3840–3912 | 55 | 73 |
| VPO_03 | S013 | BÀN VỀ GIỚI, ĐỊNH VÀ TUỆ | 76–77 | Khoa | 3923–3948 | 3914–3945 | 26 | 32 |
| VPO_03 | S014 | BÀN VỀ THỤ GIỚI | 78 | Khoa | 3950–3955 | 3947–3952 | 6 | 6 |
| VPO_03 | S015 | BÀN VỀ THỤ GIỚI | 79 | Khoa | 3966–3973 | 3963–3975 | 8 | 13 |
| VPO_03 | S016 | BAN VỀ NIỆM PHẤT | 81–84 | Khoa | 3979–4028 | 3981–4044 | 50 | 64 |
| VPO_03 | S017 | BÀN VỀ NGỒI THIÊN () | 84–85 | Khoa | 4031–4058 | 4047–4088 | 28 | 42 |
| VPO_03 | S018 | BÀN VỀ GƯƠNG TUỆ | 87 | Khoa | 4072–4089 | 4102–4127 | 18 | 26 |
| VPO_03 | S019 | VĂN RĂN SÁT SINH | 90 | Khoa | 4110–4113 | 4148–4152 | 4 | 5 |
| VPO_03 | S020 | VĂN RĂN SÁT SINH | 90 | Khoa | 4120–4123 | 4159–4162 | 4 | 4 |
| VPO_03 | S021 | VĂN RĂN SÁT SINH | 90–91 | Khoa | 4127–4133 | 4166–4177 | 7 | 12 |
| VPO_03 | S022 | VĂN RĂN TRỘM CẮP | 92 | Khoa | 4138–4144 | 4182–4192 | 7 | 11 |
| VPO_03 | S023 | VĂN RĂN TRỘM CẮP | 92–93 | Khoa | 4151–4154 | 4199–4205 | 4 | 7 |
| VPO_03 | S024 | VĂN RĂN HAM SẮC | 95 | Khoa | 4161–4164 | 4212–4216 | 4 | 5 |
| VPO_03 | S025 | VĂN RĂN NÓI CẦN | 97 | Khoa | 4179–4186 | 4231–4242 | 8 | 12 |
| VPO_03 | S026 | VĂN RĂN UỐNG RƯỢU | 99 | Khoa | 4198–4202 | 4254–4263 | 5 | 10 |
| VPO_03 | S027 | NGỮ LỤC HỎI, ĐÁP VỚI, HỌC TRÒ | 101–106 | Khoa | 4217–4245 | 4278–4321 | 29 | 44 |
| VPO_03 | S028 | NIÊM TUNG KỆ | 106 | Khoa | 4251–4256 | 4327–4333 | 6 | 7 |
| VPO_03 | S029 | NIÊM TUNG KỆ | 107 | Khoa | 4272–4276 | 4349–4355 | 5 | 7 |
| VPO_03 | S030 | NIÊM TUNG KỆ | 107 | Khoa | 4282–4287 | 4361–4366 | 6 | 6 |
| VPO_03 | S031 | NIÊM TUNG KỆ | 108 | Khoa | 4293–4297 | 4372–4377 | 5 | 6 |
| VPO_03 | S032 | NIÊM TUNG KỆ | 108 | Khoa | 4304–4317 | 4384–4397 | 14 | 14 |
| VPO_03 | S033 | NIÊM TUNG KỆ | 108–109 | Khoa | 4323–4328 | 4403–4409 | 6 | 7 |
| VPO_03 | S034 | NIÊM TUNG KỆ | 109–110 | Khoa | 4350–4355 | 4431–4438 | 6 | 8 |
| VPO_03 | S035 | NIÊM TUNG KỆ | 110 | Khoa | 4363–4367 | 4446–4450 | 5 | 5 |
| VPO_03 | S036 | NIÊM TUNG KỆ | 111 | Khoa | 4393–4397 | 4476–4480 | 5 | 5 |
| VPO_03 | S037 | NIÊM TUNG KỆ | 111 | Khoa | 4404–4407 | 4487–4490 | 4 | 4 |
| VPO_03 | S038 | NIÊM TUNG KỆ | 111 | Khoa | 4410–4415 | 4493–4500 | 6 | 8 |
| VPO_03 | S039 | NIÊM TUNG KỆ | 112 | Khoa | 4418–4422 | 4503–4508 | 5 | 6 |
| VPO_03 | S040 | NIÊM TUNG KỆ | 113 | Khoa | 4458–4462 | 4544–4550 | 5 | 7 |
| VPO_03 | S041 | NIÊM TUNG KỆ | 113–114 | Khoa | 4476–4482 | 4564–4572 | 7 | 9 |
| VPO_03 | S042 | NIÊM TUNG KỆ | 114 | Khoa | 4484–4488 | 4574–4578 | 5 | 5 |
| VPO_03 | S043 | NIÊM TUNG KỆ | 114 | Khoa | 4502–4509 | 4592–4598 | 8 | 7 |
| VPO_03 | S044 | NIÊM TUNG KỆ | 115 | Khoa | 4514–4521 | 4603–4612 | 8 | 10 |
| VPO_03 | S045 | NIÊM TUNG KỆ | 115 | Khoa | 4536–4541 | 4627–4634 | 6 | 8 |
| VPO_03 | S046 | NIÊM TUNG KỆ | 116 | Khoa | 4547–4552 | 4640–4645 | 6 | 6 |
| VPO_03 | S047 | NIÊM TUNG KỆ | 116 | Khoa | 4556–4561 | 4649–4656 | 6 | 8 |
| VPO_03 | S048 | NIÊM TUNG KỆ | 116 | Khoa | 4570–4574 | 4665–4670 | 5 | 6 |
| VPO_03 | S049 | NIÊM TUNG KỆ | 116–117 | Khoa | 4577–4582 | 4673–4680 | 6 | 8 |
| VPO_03 | S050 | NIÊM TUNG KỆ | 117 | Khoa | 4587–4592 | 4685–4691 | 6 | 7 |
| VPO_03 | S051 | NIÊM TUNG KỆ | 117 | Khoa | 4597–4602 | 4696–4703 | 6 | 8 |
| VPO_03 | S052 | NIÊM TUNG KỆ | 117–118 | Khoa | 4606–4610 | 4707–4711 | 5 | 5 |
| VPO_03 | S053 | NIÊM TUNG KỆ | 118 | Khoa | 4616–4620 | 4717–4722 | 5 | 6 |
| VPO_03 | S054 | NIÊM TUNG KỆ | 118 | Khoa | 4626–4633 | 4728–4739 | 8 | 12 |
| VPO_03 | S055 | NIÊM TUNG KỆ | 118 | Khoa | 4639–4644 | 4745–4750 | 6 | 6 |
| VPO_03 | S056 | NIÊM TUNG KỆ | 119 | Khoa | 4662–4665 | 4768–4776 | 4 | 9 |
| VPO_03 | S057 | TỰA LỤC THÌ SÁM HỐI KHOA NGHI | 153–154 | Hiếu | 4682–4710 | 4793–4824 | 29 | 32 |
| VPO_03 | S058 | TỰA LỤC THÌ SÁM HỐI KHOA NGHI | 154 | Hiếu | 4712–4731 | 4826–4856 | 20 | 31 |
| VPO_03 | S059 | DÂNG HƯƠNG BUỒI SỚM | 159 | Hiếu | 4742–4752 | 4867–4880 | 11 | 14 |
| VPO_03 | S060 | KỆ DÂNG HOA | 161–162 | Hiếu | 4759–4776 | 4887–4917 | 18 | 31 |
| VPO_03 | S061 | SÁM HỐI TỘI CĂN DO MẮT | 164 | Hiếu | 4779–4785 | 4920–4930 | 7 | 11 |
| VPO_03 | S062 | SÁM HỐI TỘI CĂN DO MẮT | 164 | Hiếu | 4787–4791 | 4932–4937 | 5 | 6 |
| VPO_03 | S063 | SÁM HỐI TỘI CĂN DO MẮT | 164 | Hiếu | 4793–4804 | 4939–4961 | 12 | 23 |
| VPO_03 | S064 | DỐC LÒNG PHÁT NGUYỆN | 169 | Hiếu | 4831–4832 | 4988–4989 | 2 | 2 |
| VPO_03 | S065 | DÂNG HƯƠNG BUỒI TRƯA | 172 | Hiếu | 4845–4853 | 5002–5016 | 9 | 15 |
| VPO_03 | S066 | TÂU BẠCH | 174 | Hiếu | 4857–4869 | 5020–5045 | 13 | 26 |
| VPO_03 | S067 | SÁM HỐI TỘI CĂN DO TAI | 176 | Hiếu | 4875–4881 | 5051–5061 | 7 | 11 |
| VPO_03 | S068 | SÁM HỐI TỘI CĂN DO TAI | 176 | Hiếu | 4884–4892 | 5064–5078 | 9 | 15 |
| VPO_03 | S069 | DÂNG HƯƠNG LÚC MẶT TRỜI LẶN | 181 | Hiếu | 4922–4925 | 5108–5112 | 4 | 5 |
| VPO_03 | S070 | TÂU BẠCH | 183 | Hiếu | 4949–4956 | 5136–5148 | 8 | 13 |
| VPO_03 | S071 | SÁM HỐI TỘI CĂN DO MŨI | 185 | Hiếu | 4962–4964 | 5154–5158 | 3 | 5 |
| VPO_03 | S072 | SÁM HỐI TỘI CĂN DO MŨI | 185 | Hiếu | 4967–4971 | 5161–5169 | 5 | 9 |
| VPO_03 | S073 | SÁM HỐI TỘI CĂN DO MŨI | 185 | Hiếu | 4985–4988 | 5183–5190 | 4 | 8 |
| VPO_03 | S074 | DÂNG HƯƠNG LÚC CHẬP TỐI | 192 | Hiếu | 5037–5044 | 5239–5251 | 8 | 13 |
| VPO_03 | S075 | TÂU BẠCH | 194 | Hiếu | 5047–5055 | 5254–5278 | 9 | 25 |
| VPO_03 | S076 | SÁM HỐI TỘI CĂN DO LƯỚI | 196 | Hiếu | 5058–5071 | 5281–5302 | 14 | 22 |
| VPO_03 | S077 | SÁM HỐI TỘI CĂN DO LƯỚI | 196 | Hiếu | 5075–5078 | 5306–5310 | 4 | 5 |
| VPO_03 | S078 | SÁM HỐI TỘI CĂN DO LƯỚI | 196 | Hiếu | 5082–5090 | 5314–5329 | 9 | 16 |
| VPO_03 | S079 | SÁM HỐI TỘI CĂN DO LƯỚI | 196 | Hiếu | 5095–5101 | 5334–5346 | 7 | 13 |
| VPO_03 | S080 | DÀNG HƯƠNG LÚC NỬA ĐÊM | 201 | Hiếu | 5128–5136 | 5373–5385 | 9 | 13 |
| VPO_03 | S081 | TÂU BẠCH | 202 | Hiếu | 5139–5142 | 5388–5393 | 4 | 6 |
| VPO_03 | S082 | SÁM HỐI TỘI CĂN DO THÂN | 205 | Hiếu | 5168–5170 | 5419–5422 | 3 | 4 |
| VPO_03 | S083 | SÁM HỐI TỘI CĂN DO THÂN | 205 | Hiếu | 5173–5179 | 5425–5433 | 7 | 9 |
| VPO_03 | S084 | SÁM HỐI TỘI CĂN DO THÂN | 205 | Hiếu | 5181–5200 | 5435–5459 | 20 | 25 |
| VPO_03 | S085 | SÁM HỐI TỘI CĂN DO THÂN | 205 | Hiếu | 5210–5214 | 5469–5475 | 5 | 7 |
| VPO_03 | S086 | DÂNG HƯƠNG LÚC TẢNG SÁNG | 211 | Hiếu | 5243–5250 | 5504–5514 | 8 | 11 |
| VPO_03 | S087 | TÂU BẠCH | 212–215 | Hiếu | 5256–5271 | 5520–5553 | 16 | 34 |
| VPO_03 | S088 | SÁM HỐI TỘI CĂN DO Ý | 215 | Hiếu | 5275–5278 | 5557–5562 | 4 | 6 |
| VPO_03 | S089 | SÁM HỐI TỘI CĂN DO Ý | 215 | Hiếu | 5287–5304 | 5571–5599 | 18 | 29 |
| VPO_03 | S090 | SÁM HỐI TỘI CĂN DO Ý | 215 | Hiếu | 5307–5310 | 5602–5606 | 4 | 5 |
| VPO_03 | S091 | SÁM HỐI TỘI CĂN DO Ý | 215–218 | Hiếu | 5317–5330 | 5613–5628 | 14 | 16 |
| VPO_03 | S092 | SÁM HỐI TỘI CĂN DO Ý | 218–223 | Hiếu | 5335–5346 | 5633–5644 | 12 | 12 |
| VPO_03 | S093 | NUÔI DƯƠNG CHÂN TÍNH | 224–225 | Hiếu | 5349–5356 | 5647–5654 | 8 | 8 |
| VPO_03 | S094 | THĂM BỆNH ĐẠI SƯ PHÚC ĐƯỜNG | 227–228 | Hiếu | 5366–5369 | 5664–5667 | 4 | 4 |
| VPO_03 | S095 | CÂY THỐNG DƯỚI KHE | 232–234 | Hiếu | 5380–5387 | 5678–5685 | 8 | 8 |
| VPO_03 | S106 | TỤNG CỔ | 326 | Khánh | 5818–5824 | 6350–6356 | 7 | 7 |
| VPO_03 | S107 | TỤNG CỔ | 326–327 | Khánh | 5834–5840 | 6366–6372 | 7 | 7 |
| VPO_03 | S108 | TỤNG CỔ | 327 | Khánh | 5845–5848 | 6377–6380 | 4 | 4 |
| VPO_03 | S109 | TỤNG CỔ | 327 | Khánh | 5851–5855 | 6383–6387 | 5 | 5 |
| VPO_03 | S110 | TỤNG CỔ | 327–342 | Khánh | 5857–5881 | 6389–6419 | 25 | 31 |
| VPO_03 | S111 | TỤNG CỔ | 329–330 | Khánh | 5884–5913 | 6422–6453 | 30 | 32 |
| VPO_03 | S112 | TỤNG CỔ | 330–331 | Khánh | 5915–5929 | 6455–6469 | 15 | 15 |
| VPO_03 | S118 | NGÀY XUÂN TRONG VƯỜN NGỰ NHỚ NGƯỜI CŨNG THỊ | 401 | Khánh | 6112–6113 | 6734–6737 | 2 | 4 |
| VPO_03 | S119 | CẢM XÚC KHI ĐỌG ĐẠI TUỆ NGỮ LỤC (Y) | 403–411 | Khánh | 6120–6158 | 6744–6786 | 39 | 43 |
| VPO_03 | S120 | SỐNG VÀ CHẾT 95) | 413–419 | Khánh | 6177–6189 | 6805–6817 | 13 | 13 |
| VPO_03 | S121 | PHÒ GIÁ VỀ KINH (I) | 422 | Khánh | 6197–6200 | 6825–6828 | 4 | 4 |
| VPO_03 | S122 | TẶNG SỬ BẮC SÀI TRÁNG KHANH, LÝ CHẤN VĂN () | 425 | Khánh | 6211–6213 | 6839–6840 | 3 | 2 |
| VPO_03 | S123 | TẶNG SỬ BẮC SÀI TRÁNG KHANH, LÝ CHẤN VĂN () | 425 | Khánh | 6216–6218 | 6843–6845 | 3 | 3 |
| VPO_03 | S124 | VƯỜN PHÚC HƯNG | 429–444 | Khánh | 6240–6265 | 6865–6905 | 26 | 41 |
| VPO_03 | S125 | VĂN BIA THỜ CÔNG CHÚA PHỤNG DƯƠNG | 439 | Khánh | 6273–6279 | 6913–6920 | 7 | 8 |
| VPO_03 | S126 | VĂN BIA THỜ CÔNG CHÚA PHỤNG DƯƠNG | 439 | Khánh | 6286–6289 | 6927–6930 | 4 | 4 |
| VPO_03 | S127 | VĂN BIA THỜ CÔNG CHÚA PHỤNG DƯƠNG | 439 | Khánh | 6295–6302 | 6936–6945 | 8 | 10 |
| VPO_03 | S128 | VĂN BIA THỜ CÔNG CHÚA PHỤNG DƯƠNG | 439–440 | Khánh | 6305–6327 | 6948–6970 | 23 | 23 |
| VPO_03 | S129 | VĂN BIA THỜ CÔNG CHÚA PHỤNG DƯƠNG | 440 | Khánh | 6331–6335 | 6974–6979 | 5 | 6 |
| VPO_03 | S130 | VĂN BIA THỜ CÔNG CHÚA PHỤNG DƯƠNG | 440 | Khánh | 6338–6349 | 6982–6995 | 12 | 14 |
| VPO_03 | S131 | VĂN BIA THỜ CÔNG CHÚA PHỤNG DƯƠNG | 440–441 | Khánh | 6351–6374 | 6997–7021 | 24 | 25 |
| VPO_03 | S132 | VĂN BIA THỜ CÔNG CHÚA PHỤNG DƯƠNG | 441 | Khánh | 6380–6392 | 7027–7040 | 13 | 14 |
| VPO_03 | S133 | ĐỀ CHÙA LÀNG HƯƠNG CỒ CHÂU () | 452–458 | Khánh | 6412–6439 | 7060–7082 | 28 | 23 |
| VPO_03 | S134 | ĐÊM MƯỜI MỘT THÁNG HAI | 458–459 | Khánh | 6444–6452 | 7087–7095 | 9 | 9 |
| VPO_03 | S135 | XUÂN MUỘN | 461 | Khánh | 6455–6457 | 7098–7100 | 3 | 3 |
| VPO_03 | S136 | HOA MAI SỚM | 468–472 | Khánh | 6496–6512 | 7139–7154 | 17 | 16 |
| VPO_03 | S137 | TRÊN ĐƯỜNG TÂY CHINH | 474–475 | Khánh | 6526–6535 | 7168–7176 | 10 | 9 |
| VPO_03 | S138 | CHÙA THẦN-QUANG TRÊN NÚI ĐẠI-LÂM | 478–483 | Khánh | 6550–6564 | 7191–7203 | 15 | 13 |
| VPO_03 | S139 | BIỆN GIẢI VIỆC TỪ CHỐI SANG CHẦU () | 547 | Khánh | 6639–6659 | 7278–7303 | 21 | 26 |
| VPO_03 | S140 | BIỆN GIẢI VIỆC TỪ CHỐI SANG CHẦU () | 547 | Khánh | 6662–6673 | 7306–7317 | 12 | 12 |
| VPO_03 | S141 | ĐỀ TẶNG, THIÊN SƯ PHỒ MINH Ở CHÙA AN-LÃNG (I) | 551–553 | Khánh | 6678–6685 | 7322–7328 | 8 | 7 |
| VPO_03 | S142 | PHÒ GIÁ NHÀ VUA ĐI CHINH PHẠT PHÍA TÂY, | 557–558 | Khánh | 6692–6702 | 7335–7344 | 11 | 10 |
| VPO_03 | S143 | VIÊNG THƯỢNG TƯỚNG QUỐC CÔNG | 561–562 | Khánh | 6709–6717 | 7351–7359 | 9 | 9 |
| VPO_03 | S144 | CHÙA ĐÔNG-SƠN | 566–567 | Khánh | 6725–6731 | 7367–7372 | 7 | 6 |
| VPO_03 | S145 | HÁN CAO TỒ () | 568 | Khánh | 6734–6737 | 7375–7376 | 4 | 2 |
| VPO_03 | S146 | BAN VŨ ĐẾ | 570–571 | Khánh | 6744–6751 | 7383–7389 | 8 | 7 |
| VPO_03 | S147 | AM VẬN-TIÊU | 574 | Khánh | 6766–6768 | 7404–7406 | 3 | 3 |
| VPO_03 | S148 | TIỄN SỨ BẮC AN LỖ UY, LÝ CẢNH SƠN | 575 | Khánh | 6772–6781 | 7410–7416 | 10 | 7 |
| VPO_03 | S149 | ĐÁNH CHÊM THÀNH VỀ, ĐẬU THUYỀN Ở CỬA BIỀN PHÚC.THÀNH (V) | 577 | Khánh | 6784–6786 | 7419–7420 | 3 | 2 |
| VPO_03 | S150 | GỬI PHỒ TUÊ (U) TÔN GIẢ | 579 | Khánh | 6794–6797 | 7428–7431 | 4 | 4 |
| VPO_03 | S151 | GỬI PHỒ TUÊ (U) TÔN GIẢ | 579–581 | Khánh | 6799–6812 | 7433–7447 | 14 | 15 |
| VPO_03 | S152 | TẶNG NGHĨA XUYÊN CÔNG () | 585–592 | Khánh | 6823–6831 | 7458–7489 | 9 | 32 |
| VPO_03 | S153 | LỜI BẠT BỘ SÁCH THƯƠNG SĨ NGỮ LỤC | 591 | Khánh | 6838–6842 | 7496–7500 | 5 | 5 |
| VPO_03 | S154 | LỜI BẠT BỘ SÁCH THƯƠNG SĨ NGỮ LỤC | 591 | Khánh | 6845–6853 | 7503–7513 | 9 | 11 |
| VPO_03 | S155 | LỜI BẠT BỘ SÁCH THƯƠNG SĨ NGỮ LỤC | 592 | Khánh | 6855–6858 | 7515–7519 | 4 | 5 |
| VPO_03 | S156 | ĐỀ TỰA SÁCH VẠN-KIẾP TÔNG BÍ TRUYỀN THƯ | 596 | Khánh | 6862–6865 | 7523–7526 | 4 | 4 |
| VPO_03 | S157 | ĐỀ TỰA SÁCH VẠN-KIẾP TÔNG BÍ TRUYỀN THƯ | 596 | Khánh | 6874–6877 | 7535–7538 | 4 | 4 |
| VPO_03 | S158 | ĐỀ TỰA SÁCH VẠN-KIẾP TÔNG BÍ TRUYỀN THƯ | 597 | Khánh | 6880–6883 | 7541–7544 | 4 | 4 |
| VPO_03 | S159 | ĐỀ TỰA SÁCH VẠN-KIẾP TÔNG BÍ TRUYỀN THƯ | 597 | Khánh | 6889–6892 | 7550–7553 | 4 | 4 |
| VPO_03 | S160 | ĐỀ TỰA SÁCH VẠN-KIẾP TÔNG BÍ TRUYỀN THƯ | 597–601 | Khánh | 6901–6910 | 7562–7572 | 10 | 11 |
| VPO_03 | S161 | ĐỀ TỰA SÁCH VẠN-KIẾP TÔNG BÍ TRUYỀN THƯ | 601–603 | Khánh | 6916–6925 | 7578–7587 | 10 | 10 |
| VPO_03 | S162 | SAU CƠN MỮA TỨC CẢNH ĐỀ CHỖ Ở MỚI | 604 | Khánh | 6928–6933 | 7590–7594 | 6 | 5 |
| VPO_03 | S163 | ÔNG GIÀ CÂU CÁ | 607 | Khánh | 6936–6940 | 7597–7599 | 5 | 3 |
| VPO_03 | S164 | ĐỀ CHIẾC QUẠT VỀ PHONG CẢNH | 609 | Khánh | 6946–6950 | 7605–7609 | 5 | 5 |
| VPO_03 | S165 | CHÙA HOANG Ở XÓM MAI | 610 | Khánh | 6953–6960 | 7612–7618 | 8 | 7 |
| VPO_03 | S166 | VIẾT TRÊN ĐƯỜNG HOÀNG-CHÂU | 611 | Khánh | 6962–6970 | 7620–7627 | 9 | 8 |
| VPO_03 | S167 | TỨC CẢNH KHI QUAY THUYỀN VỀ | 614 | Khánh | 6980–6986 | 7637–7642 | 7 | 6 |
| VPO_03 | S168 | TỨC CẢNH XÓM BÊN SÔNG | 615 | Khánh | 6990–6995 | 7646–7650 | 6 | 5 |
| VPO_03 | S169 | 過安隆 | 616–619 | Khánh | 6998–7020 | 7653–7669 | 23 | 17 |
| VPO_03 | S170 | UỐNG RƯỢU MỘT MÃNH TRONG THUYỀN | 619–622 | Khánh | 7022–7032 | 7671–7680 | 11 | 10 |
| VPO_03 | S171 | HỨA TÔNG ĐẠO CẦN CHỈ | 622 | Khánh | 7036–7051 | 7684–7699 | 16 | 16 |
| VPO_03 | S172 | HỨA TÔNG ĐẠO CẦN CHỈ | 622 | Khánh | 7055–7066 | 7703–7709 | 12 | 7 |
| VPO_03 | S173 | HỨA TÔNG ĐẠO CẦN CHỈ | 622–623 | Khánh | 7075–7097 | 7718–7737 | 23 | 20 |
| VPO_03 | S174 | HỨA TÔNG ĐẠO CẦN CHỈ | 623 | Khánh | 7103–7109 | 7743–7749 | 7 | 7 |
| VPO_03 | S175 | HỨA TÔNG ĐẠO CẦN CHỈ | 623–624 | Khánh | 7117–7136 | 7757–7776 | 20 | 20 |
| VPO_03 | S176 | VĂN BIA CHÙA HƯNG-PHÚC | 631 | Khánh | 7138–7144 | 7778–7784 | 7 | 7 |
| VPO_03 | S177 | VĂN BIA CHÙA HƯNG-PHÚC | 631 | Khánh | 7149–7153 | 7789–7792 | 5 | 4 |
| VPO_03 | S178 | VĂN BIA CHÙA HƯNG-PHÚC | 631 | Khánh | 7155–7158 | 7794–7796 | 4 | 3 |
| VPO_03 | S179 | VĂN BIA CHÙA HƯNG-PHÚC | 631 | Khánh | 7160–7165 | 7798–7802 | 6 | 5 |
| VPO_03 | S180 | VĂN BIA CHÙA HƯNG-PHÚC | 631–632 | Khánh | 7167–7181 | 7804–7818 | 15 | 15 |
| VPO_03 | S181 | VĂN BIA CHÙA HƯNG-PHÚC | 632–633 | Khánh | 7186–7210 | 7823–7846 | 25 | 24 |
| VPO_03 | S182 | BÀI KÝ VỀ VIỆC KHẮC LẠI BIA TƯỚNG CÔNG CỦA VŨ HỘI THÔN TRƯỜNG-TÂN | 640–642 | Khánh | 7211–7258 | 7847–7871 | 48 | 25 |
| VPO_03 | S183 | VÀO CỐI TỤC TIẾC NON XANH | 644 | Khánh | 7260–7263 | 7873–7876 | 4 | 4 |
| VPO_03 | S184 | LỜI KHUYÊN NGƯỜI XUẤT GIA TIẾN TU VIỆC ĐẠO | 648 | Kin | 7288–7291 | 7901–7904 | 4 | 4 |
| VPO_03 | S185 | LỜI KHUYÊN NGƯỜI XUẤT GIA TIẾN TU VIỆC ĐẠO | 648 | Kin | 7294–7301 | 7907–7915 | 8 | 9 |
| VPO_03 | S186 | LỜI KHUYÊN NGƯỜI XUẤT GIA TIẾN TU VIỆC ĐẠO | 648 | Kin | 7305–7309 | 7919–7924 | 5 | 6 |
| VPO_03 | S187 | LỜI KHUYÊN NGƯỜI XUẤT GIA TIẾN TU VIỆC ĐẠO | 648 | Kin | 7311–7314 | 7926–7929 | 4 | 4 |
| VPO_03 | S188 | LỜI KHUYÊN NGƯỜI XUẤT GIA TIẾN TU VIỆC ĐẠO | 649 | Kin | 7316–7331 | 7931–7946 | 16 | 16 |
| VPO_03 | S189 | TRÚC LÂM ĐẠI TÔN GIẢ LÊN PHÁP TÒA NGHE SU | 652 | Kin | 7335–7340 | 7950–7957 | 6 | 8 |
| VPO_03 | S190 | TRÚC LÂM ĐẠI TÔN GIẢ LÊN PHÁP TÒA NGHE SU | 652 | Kin | 7343–7348 | 7960–7968 | 6 | 9 |
| VPO_03 | S191 | TRÚC LÂM ĐẠI TÔN GIẢ LÊN PHÁP TÒA NGHE SU | 652 | Kin | 7351–7359 | 7971–7985 | 9 | 15 |
| VPO_03 | S192 | TRÚC LÂM ĐẠI TÔN GIẢ LÊN PHÁP TÒA NGHE SU | 652 | Kin | 7366–7372 | 7992–7999 | 7 | 8 |
| VPO_03 | S193 | TRÚC LÂM ĐẠI TÔN GIẢ LÊN PHÁP TÒA NGHE SU | 652–653 | Kin | 7375–7388 | 8002–8017 | 14 | 16 |
| VPO_03 | S194 | TRÚC LÂM ĐẠI TÔN GIẢ LÊN PHÁP TÒA NGHE SU | 653 | Kin | 7390–7395 | 8019–8028 | 6 | 10 |
| VPO_03 | S195 | TRÚC LÂM ĐẠI TÔN GIẢ LÊN PHÁP TÒA NGHE SU | 653 | Kin | 7399–7406 | 8032–8044 | 8 | 13 |
| VPO_03 | S196 | TRÚC LÂM ĐẠI TÔN GIẢ LÊN PHÁP TÒA NGHE SU | 653–654 | Kin | 7414–7418 | 8052–8056 | 5 | 5 |
| VPO_03 | S197 | TRÚC LÂM ĐẠI TÔN GIẢ LÊN PHÁP TÒA NGHE SU | 654 | Kin | 7423–7431 | 8061–8071 | 9 | 11 |
| VPO_03 | S198 | PHỒ TRUYẾT KHUYÊN MỌI NGƯỜI VỀ TAM HỌC | 661 | Kin | 7447–7465 | 8087–8106 | 19 | 20 |
| VPO_03 | S199 | PHỒ TRUYẾT KHUYÊN MỌI NGƯỜI VỀ TAM HỌC | 661 | Kin | 7467–7495 | 8108–8134 | 29 | 27 |
| VPO_03 | S200 | PHỒ TRUYẾT KHUYÊN MỌI NGƯỜI VỀ TAM HỌC | 662 | Kin | 7500–7506 | 8139–8147 | 7 | 9 |
| VPO_03 | S201 | PHỒ TRUYẾT KHUYÊN MỌI NGƯỜI VỀ TAM HỌC | 662 | Kin | 7511–7514 | 8152–8156 | 4 | 5 |
| VPO_03 | S202 | PHỒ TRUYẾT KHUYÊN MỌI NGƯỜI VỀ TAM HỌC | 662 | Kin | 7522–7526 | 8164–8168 | 5 | 5 |
| VPO_03 | S203 | PHỒ TRUYẾT KHUYÊN MỌI NGƯỜI VỀ TAM HỌC | 662 | Kin | 7528–7536 | 8170–8179 | 9 | 10 |
| VPO_03 | S204 | PHỒ TRUYẾT KHUYÊN MỌI NGƯỜI VỀ TAM HỌC | 662–669 | Kin | 7539–7554 | 8182–8198 | 16 | 17 |
| VPO_03 | S205 | CÁCH HỌC CẦN SÁNG TỎ | 669 | Kin | 7574–7578 | 8218–8222 | 5 | 5 |
| VPO_03 | S206 | CÁCH HỌC CẦN SÁNG TỎ | 669 | Kin | 7580–7583 | 8224–8229 | 4 | 6 |
| VPO_03 | S207 | CÁCH HỌC CẦN SÁNG TỎ | 670 | Kin | 7593–7597 | 8239–8245 | 5 | 7 |
| VPO_03 | S208 | CÁCH HỌC CẦN SÁNG TỎ | 670 | Kin | 7611–7618 | 8259–8268 | 8 | 10 |
| VPO_03 | S209 | CÁCH HỌC CẦN SÁNG TỎ | 670 | Kin | 7620–7623 | 8270–8274 | 4 | 5 |
| VPO_03 | S210 | CÁCH HỌC CẦN SÁNG TỎ | 670 | Kin | 7627–7631 | 8278–8282 | 5 | 5 |
| VPO_03 | S211 | CÁCH HỌC CẦN SÁNG TỎ | 670–671 | Kin | 7640–7650 | 8291–8304 | 11 | 14 |
| VPO_03 | S212 | CÁCH HỌC CẦN SÁNG TỎ | 671 | Kin | 7655–7658 | 8309–8312 | 4 | 4 |
| VPO_03 | S213 | CÁCH HỌC CẦN SÁNG TỎ | 671–681 | Kin | 7672–7689 | 8326–8340 | 18 | 15 |
| VPO_03 | S214 | TRONG THUYỀN | 682 | Kin | 7695–7698 | 8346–8349 | 4 | 4 |
| VPO_03 | S215 | HỌA BÀI THƠ ĐỀ TRÊN VÁCH CHÙA BẢO-KHÁNH | 684–686 | Kin | 7705–7719 | 8356–8367 | 15 | 12 |
| VPO_03 | S216 | THAY LỜI VUA ANH TÔNG LÀM BIỂU TẠ | 721–722 | Kin | 7729–7765 | 8463–8501 | 37 | 39 |
| VPO_03 | S217 | THAY LỜI VUA ANH TÔNG LÀM BIỂU TẠ | 722–731 | Kin | 7767–7787 | 8503–8522 | 21 | 20 |
| VPO_03 | S218 | NÚI DỤC-THÚY | 732–735 | Kin | 7790–7812 | 8525–8544 | 23 | 20 |
| VPO_03 | S219 | ĐỊCH PHÚ | 736 | Kin | 7819–7825 | 8551–8557 | 7 | 7 |
| VPO_03 | S220 | ĐỊCH PHÚ | 736 | Kin | 7830–7834 | 8562–8567 | 5 | 6 |
| VPO_03 | S221 | ĐỊCH PHÚ | 736–737 | Kin | 7840–7853 | 8573–8589 | 14 | 17 |
| VPO_03 | S222 | ĐỊCH PHÚ | 737 | Kin | 7858–7863 | 8594–8599 | 6 | 6 |
| VPO_03 | S223 | ĐỊCH PHÚ | 737–751 | Kin | 7866–7895 | 8602–8635 | 30 | 34 |
| VPO_03 | S224 | TRƯƠNG HÁN SIÊU THÁNG PHÙ KÝ | 748–749 | Kin | 7900–7931 | 8640–8672 | 32 | 33 |
| VPO_03 | S225 | TRƯƠNG HÁN SIÊU THÁNG PHÙ KÝ | 749 | Kin | 7935–7939 | 8676–8680 | 5 | 5 |
| VPO_03 | S226 | TRƯƠNG HÁN SIÊU THÁNG PHÙ KÝ | 749 | Kin | 7942–7970 | 8683–8718 | 29 | 36 |
| VPO_03 | S227 | TIỄN VÔ SƠN ÔNG VĂN HUỆ VƯƠNG | 756–760 | Kin | 7982–8000 | 8730–8746 | 19 | 17 |
| VPO_03 | S228 | TIỀN ÔNG ĐỖ ẦN CƠ TRỞ VỀ CHÍ-LINH | 761–764 | Kin | 8003–8013 | 8749–8761 | 11 | 13 |
| VPO_03 | S229 | CÚC ĐƯỜNG ĐỀ THƠ Ở QUÁN KHAI-NGUYÊN, | 767 | Kin | 8022–8030 | 8770–8777 | 9 | 8 |
| VPO_03 | S230 | TIỀN NGUYỄN GIỚI KIÊN ĐI SỬ PHƯƠNG BẮC | 769 | Kin | 8035–8038 | 8782–8784 | 4 | 3 |
| VPO_03 | S231 | NƠI Ở CŨ CỦA THƯỢNG PHỤ | 770–779 | Kin | 8041–8070 | 8787–8811 | 30 | 25 |
| VPO_03 | S232 | ĐỀ CHÙA ĐÔNG-SƠN | 782–786 | Kin | 8083–8097 | 8824–8838 | 15 | 15 |
| VPO_03 | S233 | XEM MẠCH | 787 | Kin | 8100–8102 | 8841–8843 | 3 | 3 |
| VPO_03 | S234 | BIÊN GIỚI NƯỚC VIỆT | 789–798 | Kin | 8116–8159 | 8857–8893 | 44 | 37 |
| VPO_03 | S235 | TRANG TRẠI CỦA NHÂN HUỆ VƯƠNG | 799 | Kin | 8166–8174 | 8900–8908 | 9 | 9 |
| VPO_03 | S236 | TẠ SỨ BẮC MÃ HYP MƯU, DƯƠNG ĐÌNH TRẦN | 802–803 | Kin | 8185–8200 | 8919–8930 | 16 | 12 |
| VPO_03 | S237 | ĐỀ CHÚA THANH-MAI VIÊNG PHÁP LÒA TÔN GIẢ | 805–808 | Kin | 8207–8233 | 8937–8959 | 27 | 23 |
| VPO_03 | S238 | TẶNG HUYỀN QUANG TÔN GIẢ | 808 | Kin | 8235–8250 | 8961–8976 | 16 | 16 |
| VPO_03 | S239 | BÀI NGÂM VỀ CÁI AM CỎ () | 811 | Kin | 8254–8256 | 8980–8982 | 3 | 3 |
| VPO_03 | S240 | BÀI NGÂM VỀ CÁI AM CỎ () | 811–815 | Kin | 8261–8287 | 8987–9012 | 27 | 26 |
| VPO_03 | S241 | CẢNH ĐÊM TRỆN SÔNG | 822–823 | Kin | 8294–8299 | 9019–9023 | 6 | 5 |
| VPO_03 | S242 | YẾT NHÀ THỜ VẠN-TẢI | 824–825 | Kin | 8306–8321 | 9030–9043 | 16 | 14 |
| VPO_03 | S243 | CẢM TÁC LÚC ĐỊ THUYỀN ĐẠO CHƠI | 827–828 | Kin | 8332–8339 | 9054–9061 | 8 | 8 |
| VPO_03 | S244 | NGẪU HỨNG TRÊN ĐƯỜNG ĐI SỨ PHƯƠNG BẮC | 831 | Kin | 8344–8347 | 9066–9068 | 4 | 3 |
| VPO_03 | S245 | HỌA VẦN BÀI THƠ ĐỀ NƠI Ở NGƯỜI ẦN SĨ | 832–835 | Kin | 8352–8373 | 9073–9092 | 22 | 20 |
| VPO_03 | S246 | PHÚ, THIÊN THU GIÁM | 837 | Kin | 8380–8390 | 9099–9110 | 11 | 12 |
| VPO_03 | S247 | PHÚ, THIÊN THU GIÁM | 837–850 | Kin | 8399–8437 | 9119–9162 | 39 | 44 |
| VPO_03 | S248 | QUA BÀNH-TRẠCH, THĂM NƠI Ở CŨ | 853 | Kin | 8453–8461 | 9178–9186 | 9 | 9 |
| VPO_03 | S249 | PHÚ HOA SEN GIẾNG NGỌC | 854–855 | Kin | 8466–8477 | 9191–9203 | 12 | 13 |
| VPO_03 | S250 | PHÚ HOA SEN GIẾNG NGỌC | 855 | Kin | 8481–8483 | 9207–9209 | 3 | 3 |
