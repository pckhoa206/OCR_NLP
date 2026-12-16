# Kiểm Toán Chất Lượng Mẫu Phân Tầng 400 Dòng (Sau Vòng 2 — CV04)

- **Phương pháp**: **Kiểm toán bán tự động có AI hỗ trợ (Automated + AI-assisted sample audit)**; yêu cầu **4 thành viên đối soát chéo xác nhận thủ công** ở mục 4 trước khi nộp bản cuối cùng.
- **Hạt giống lấy mẫu cố định**: `random.Random(20261215)`.
- **Thiết kế mẫu**: `400` dòng nội dung (`is_title == 0`), lấy **`100` dòng / thành viên**, phân tầng tỷ lệ theo số dòng của từng thành viên trên `VPO_01`, `VPO_02` và `VPO_03` (`CV04_VPO_0x/04_dong_hang/VPO_0x_parallel.tsv` + `VPO_0x_provenance.tsv`).
- **Tiêu chí rà tự động trên mỗi dòng mẫu**: (1) kiểm tra cột bắt buộc rỗng (`Hán`, `Phiên âm`, `Dịch nghĩa/Dịch thơ`), (2) khớp độ dài & từ điển âm Hán–Việt (`verify_han_phien_am_pair`, cờ khi lệch số âm tiết hoặc `confidence < 0.25`), (3) phát hiện rò rỉ tiểu sử/chú thích Type B (`_LEAKAGE_RE`), (4) tỷ lệ từ Việt / chữ Hán ngoài `[0.7, 4.5]`, (5) đối chiếu số đếm (`check_number_consistency`).

## 1. Tổng hợp kết quả trên 400 dòng mẫu

| Nhóm phân loại | Số dòng | Tỷ lệ / 400 | Diễn giải trung thực |
| :--- | ---: | ---: | :--- |
| Sạch hoàn toàn (0 cờ tự động) | 321 | 80.25% | Đủ Hán–Âm–Việt, khớp số chữ/âm tiết, không lệch từ điển, không rò rỉ |
| Cờ giả / trường hợp hợp lệ | 15 | 3.75% | Dóng hàng đúng; bị bắt do chú thích ngoặc đơn `(tây)/(vong)/(kim)`, số đếm viết chữ Việt, hoặc dịch cô đọng / bia khuyết `口` |
| Nhiễu OCR đơn lẻ (vẫn khớp câu) | 41 | 10.25% | Bốn cột dóng đúng vị trí câu, nhưng PaddleOCR rớt 1–3 chữ đầu/cuối dòng hoặc VietOCR lẫn 1 ký tự nhiễu |
| **Lỗi thực chất cần lưu tâm** | **23** | **5.75%** | Gồm `7` dòng khuyết Phiên âm, `8` dòng lệch/dồn ranh giới ngoài cụm đã sửa, `8` dòng thiếu/dính vế hoặc vỡ OCR |
| **Tổng số dòng có >= 1 cờ thô** | **79** | **19.75%** | Tổng số dòng kích hoạt ít nhất 1 quy tắc nghiêm ngặt (`79/400`) |

### Phân bố theo thành viên (mỗi người 100 dòng mẫu)

| Thành viên | Phân tầng `VPO_01 / 02 / 03` | Tổng mẫu | Sạch (0 cờ) | Cờ giả | Nhiễu OCR (khớp câu) | Lỗi thực chất |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| Phạm Chấn Khoa (`khoa`) | `11 / 22 / 67` | 100 | 85 | 4 | 6 | 5 |
| Trần Trung Hiếu (`hieu`) | `14 / 24 / 62` | 100 | 75 | 6 | 16 | 3 |
| Lê Gia Khánh (`khanh`) | `14 / 22 / 64` | 100 | 78 | 3 | 10 | 9 |
| Cái Hoàng Bảo Kin (`kin`) | `15 / 24 / 61` | 100 | 83 | 2 | 9 | 6 |

### Phân bố theo bộ sách & loại cờ thô

- **Theo bộ sách**: `VPO_01`: `9/54` (`16,67%`), `VPO_02`: `11/92` (`11,96%`), `VPO_03`: `59/254` (`23,23%`).
- **Theo loại cờ thô** *(một dòng có thể kích hoạt nhiều cờ)*: `PA_LEN_MISMATCH = 58`, `LOW_PHONETIC_CONF = 41`, `LENGTH_RATIO = 10`, `NUMBER_MISMATCH = 8`, `EMPTY_PHIEN_AM = 7`, `TYPE_B_LEAKAGE = 0`, `EMPTY_HAN = 0`, `EMPTY_VIET = 0`.
- **Nhận xét thẳng thắn**: Việc chỉ sửa các cụm theo bảng phản hồi vòng 1 giúp xử lý sạch `3.649/3.649` dòng được gắn nhãn "Sai ghép/ranh" (và triệt tiêu hoàn toàn chuỗi lệch liên tiếp `>= 3` + rò rỉ Type B/Type C), nhưng mẫu ngẫu nhiên 400 dòng cho thấy vẫn còn `5.75%` (23/400 dòng) lỗi thực chất nằm ở các đoạn không nằm trong bảng đánh dấu vòng 1 (chủ yếu ở phần chữ Hán viết tay/mờ của `VPO_03` như `L3059–L3084`, `L3369`, `L5116` và các câu thiếu Phiên âm).

## 2. Danh sách chi tiết toàn bộ 79 dòng có cờ

| # | Sách & Dòng | Thành viên | PDF (H→V) | Cờ tự động | Phân loại rà | Nhận xét cụ thể | Hán (trích) |
| ---: | :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| 1 | `VPO_01 L140` | `khoa` | `56→56` | `LENGTH_RATIO(0.60, han=10, viet=6)` | Cờ giả / hợp lệ | Dóng khớp; tỉ lệ 0,60 do dịch nghĩa cô đọng 6 tiếng | 故有聞舍本而聞末者耶 |
| 2 | `VPO_01 L169` | `khoa` | `66→66` | `PA_LEN_MISMATCH(10!=11)` | Nhiễu OCR cột nguồn (khớp câu) | Khớp câu; VietOCR dư ký tự nhiễu 'a' trong Phiên âm | 使子路問之曰子之哭也 |
| 3 | `VPO_02 L302` | `khoa` | `186→192` | `PA_LEN_MISMATCH(6!=8), LOW_PHONETIC_CONF(0.19)` | Cờ giả / hợp lệ | Khớp câu; Phiên âm có chú thích '(tây)' nên 8 vs 6 âm tiết | 日流西，月流西， |
| 4 | `VPO_03 L122` | `khoa` | `23→93` | `EMPTY_PHIEN_AM, PA_LEN_MISMATCH(5!=0), LOW_PHONETIC_CONF(0.00)` | Khuyết Phiên âm (nguồn/OCR) | Cột Phiên âm trống; cần kiểm tra bản in để bổ sung nếu sách có | 允為人君者。 |
| 5 | `VPO_03 L125` | `khoa` | `23→27` | `EMPTY_PHIEN_AM, PA_LEN_MISMATCH(9!=0), LOW_PHONETIC_CONF(0.00)` | Khuyết Phiên âm (nguồn/OCR) | Cột Phiên âm trống; Hán và Dịch nghĩa khớp câu | 今天下欲逃陛下歸之。 |
| 6 | `VPO_03 L126` | `khoa` | `23→27` | `EMPTY_PHIEN_AM, PA_LEN_MISMATCH(8!=0), LOW_PHONETIC_CONF(0.00)` | Khuyết Phiên âm (nguồn/OCR) | Cột Phiên âm trống; Hán và Dịch nghĩa khớp câu | 則陛下安得不歸哉 |
| 7 | `VPO_03 L133` | `khoa` | `23→651` | `EMPTY_PHIEN_AM, PA_LEN_MISMATCH(12!=0), LOW_PHONETIC_CONF(0.00)` | Khuyết Phiên âm (nguồn/OCR) | Cột Phiên âm trống; Hán và Dịch nghĩa khớp câu | 問道。及諸大教等經。無不參究 |
| 8 | `VPO_03 L187` | `khoa` | `29→32` | `NUMBER_MISMATCH(萬)` | Cờ giả / hợp lệ | Dóng khớp; '萬' được dịch ý thành 'trăm việc' | 機雖有萬。 |
| 9 | `VPO_03 L363` | `khoa` | `50→52` | `PA_LEN_MISMATCH(7!=14)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa khớp; Phiên âm bị lặp cụm 'ngục nội 176...' | 獄內方為一晝夜。 |
| 10 | `VPO_03 L580` | `khoa` | `79→79` | `PA_LEN_MISMATCH(4!=5)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa khớp; Phiên âm lẫn 'sảm hồi gia' | 若不悔者， |
| 11 | `VPO_03 L591` | `khoa` | `79→80` | `PA_LEN_MISMATCH(9!=8), LOW_PHONETIC_CONF(0.03)` | Nhiễu OCR cột nguồn (khớp câu) | Hán mất chữ đầu '此' ở đầu câu; PA/Nghĩa khớp | 此蓋古人以戒為船筏 |
| 12 | `VPO_03 L641` | `khoa` | `81→83` | `LOW_PHONETIC_CONF(0.07)` | Nhiễu OCR cột nguồn (khớp câu) | Hán '純燕' OCR nhầm từ '純熟'; Nghĩa đúng | 心性純燕。 |
| 13 | `VPO_03 L912` | `khoa` | `101→104` | `PA_LEN_MISMATCH(10!=5), LOW_PHONETIC_CONF(0.07)` | Lỗi thực chất (thiếu Phiên âm vế đầu) | Hán & Nghĩa đủ 2 câu (10 chữ), Phiên âm thiếu vế đầu | 古今無異路達者共同途。 |
| 14 | `VPO_03 L1009` | `khoa` | `108→136` | `NUMBER_MISMATCH(萬)` | Cờ giả / hợp lệ | Dóng khớp; '萬里' dịch ý thành 'đường dài' | 接踵徒劳萬里程 |
| 15 | `VPO_03 L1033` | `khoa` | `109→123` | `PA_LEN_MISMATCH(6!=7)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt chữ cuối '絲', PA đủ 'ty' | 直饒不犯毫芒 |
| 16 | `VPO_01 L276` | `hieu` | `110→110` | `PA_LEN_MISMATCH(8!=7)` | Nhiễu OCR cột nguồn (khớp câu) | Hán '畫...囍美' OCR nhầm nhẹ của '盡東南之美'; 4 cột khớp | 賓主畫東南之囍美 |
| 17 | `VPO_01 L308` | `hieu` | `118→118` | `NUMBER_MISMATCH(四)` | Cờ giả / hợp lệ | Dóng khớp; '四' dịch là 'bốn' (OCR 'bòn') nên bị bắt nhầm số | 四美具，二難托 |
| 18 | `VPO_01 L406` | `hieu` | `154→154` | `LOW_PHONETIC_CONF(0.20)` | Nhiễu OCR cột nguồn (khớp câu) | Dóng khớp; PA 'hồi' OCR nhầm của 'hồ' | 浩浩乎 |
| 19 | `VPO_01 L481` | `hieu` | `172→172` | `PA_LEN_MISMATCH(9!=8)` | Nhiễu OCR cột nguồn (khớp câu) | Hán OCR nhầm nét ('悁悁...寢寐'), PA/Nghĩa/Thơ khớp | 情指心目分寢麻見之 |
| 20 | `VPO_01 L486` | `hieu` | `174→174` | `PA_LEN_MISMATCH(8!=10)` | Nhiễu OCR cột nguồn (khớp câu) | Dóng khớp; VietOCR nhận nhầm dấu '!' thành chữ 'l' | 鴻呼憶嘻時耶命耶 |
| 21 | `VPO_02 L569` | `hieu` | `242→243` | `PA_LEN_MISMATCH(7!=8), LOW_PHONETIC_CONF(0.17)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa–Thơ khớp; PA lặp tiếng cuối 'trụ' | 壯氣雄威橫宇宙 |
| 22 | `VPO_02 L655` | `hieu` | `256→258` | `EMPTY_PHIEN_AM, PA_LEN_MISMATCH(4!=0), LOW_PHONETIC_CONF(0.00)` | Khuyết Phiên âm (nguồn/OCR) | Cột Phiên âm trống; Hán–Nghĩa–Thơ khớp câu điệp '夫夫婦婦' | 夫夫婦婦 |
| 23 | `VPO_02 L775` | `hieu` | `282→283` | `PA_LEN_MISMATCH(7!=8), LOW_PHONETIC_CONF(0.06)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa–Thơ khớp; PA dư chữ nhiễu 'thu' ở đầu | 千思萬想約佳期 |
| 24 | `VPO_02 L786` | `hieu` | `284→285` | `PA_LEN_MISMATCH(8!=9)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa–Thơ khớp; PA dư 1 tiếng nhiễu cuối dòng | 掩捲長嵯短憶花生 |
| 25 | `VPO_02 L927` | `hieu` | `310→311` | `PA_LEN_MISMATCH(11!=12)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa khớp; PA dư tiếng 'xã' | 禮部引我國伶工，前入唱曲， |
| 26 | `VPO_02 L970` | `hieu` | `316→319` | `PA_LEN_MISMATCH(3!=6)` | Lỗi thực chất (Hán thiếu điệp câu) | Hán còn 1 vế '月團團' (3 chữ), PA/Nghĩa/Thơ đủ 2 vế | 月團團 |
| 27 | `VPO_03 L1411` | `hieu` | `153→155` | `PA_LEN_MISMATCH(9!=10)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa khớp; PA thêm chữ 'sám' | 滌身心之塵垢者。禮也 |
| 28 | `VPO_03 L1499` | `hieu` | `160→160` | `PA_LEN_MISMATCH(7!=8), LOW_PHONETIC_CONF(0.08)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa–Thơ khớp; PA bị nhiễu OCR dấu/chữ | 沉水禪林香馥郁 |
| 29 | `VPO_03 L1544` | `hieu` | `164→165` | `LOW_PHONETIC_CONF(0.07)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa khớp; PA bị VietOCR đọc sai ('phi Nhiều trung tiên') | 若不憾前 |
| 30 | `VPO_03 L1551` | `hieu` | `164→165` | `LENGTH_RATIO(0.67, han=6, viet=4)` | Cờ giả / hợp lệ | Hán–PA–Nghĩa khớp ý ('Mắt ngó dông dài:' 4 tiếng) | 予持瞥眼妄金。 |
| 31 | `VPO_03 L1629` | `hieu` | `172→173` | `NUMBER_MISMATCH(三)` | Cờ giả / hợp lệ | Dóng khớp; '三昧' (tam muội) dịch gọn thành 'lửa định' | 祥煙居處智由三脉火燃 |
| 32 | `VPO_03 L1663` | `hieu` | `174→175` | `PA_LEN_MISMATCH(9!=10)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa khớp; PA lẫn tiếng 'thảm' | 異日定歸苦趣當生信， |
| 33 | `VPO_03 L1779` | `hieu` | `185→185` | `LENGTH_RATIO(0.50, han=4, viet=2)` | Lỗi thực chất (lệch ranh giới) | Hán '沉燒檀熱' đi với Nghĩa quá ngắn 'Phật đài,' | 沉燒檀熱 |
| 34 | `VPO_03 L1783` | `hieu` | `185→185` | `LOW_PHONETIC_CONF(0.12)` | Nhiễu OCR cột nguồn (khớp câu) | Hán dính 1 chữ '桃' của câu sau; Nghĩa khớp | 客無厭倦桃 |
| 35 | `VPO_03 L1784` | `hieu` | `185→185` | `PA_LEN_MISMATCH(8!=7)` | Nhiễu OCR cột nguồn (khớp câu) | Hán mất chữ đầu '桃' từ câu trước; PA/Nghĩa khớp | 顏杏臉拽去肯離覺 |
| 36 | `VPO_03 L1899` | `hieu` | `196→197` | `LENGTH_RATIO(0.67, han=3, viet=2)` | Cờ giả / hợp lệ | Hán '臣某等。' dịch gọn 'bọn chúng:' (2 tiếng) là hợp lệ | 臣某等。 |
| 37 | `VPO_03 L2249` | `hieu` | `218→219` | `PA_LEN_MISMATCH(7!=8), LOW_PHONETIC_CONF(0.06)` | Nhiễu OCR cột nguồn (khớp câu) | Hán mất chữ '十' đầu câu ('工願'<-'十一願'); PA/Nghĩa/Thơ đủ | 工願寬壞諾佛教 |
| 38 | `VPO_03 L2393` | `hieu` | `249→249` | `PA_LEN_MISMATCH(7!=8)` | Cờ giả / hợp lệ | Dóng khớp; PA có chú thích '(vong)' nên 8 vs 7 âm tiết | 一時筌網也都忘。 |
| 39 | `VPO_03 L2404` | `hieu` | `252→252` | `PA_LEN_MISMATCH(7!=8)` | Cờ giả / hợp lệ | Dóng khớp; PA có chú thích '(kim)' nên 8 vs 7 âm tiết | 聖學高明達古今 |
| 40 | `VPO_03 L2503` | `hieu` | `265→265` | `PA_LEN_MISMATCH(6!=7), LOW_PHONETIC_CONF(0.16)` | Nhiễu OCR cột nguồn (khớp câu) | Hán mất chữ đầu '千' & nhầm '耳'->'哥'; PA/Nghĩa/Thơ đủ | 年熊哥碧叢叢 |
| 41 | `VPO_01 L606` | `khanh` | `212→212` | `LENGTH_RATIO(0.67, han=6, viet=4)` | Cờ giả / hợp lệ | Hán 6 chữ dịch Nghĩa gọn 4 chữ + đủ 2 câu Thơ | 黔其廬，赭其垣 |
| 42 | `VPO_02 L1112` | `khanh` | `343→344` | `LENGTH_RATIO(0.64, han=14, viet=9)` | Lỗi thực chất (thiếu vế Dịch nghĩa) | Hán 2 câu (14 chữ), Nghĩa mới có câu đầu (9 tiếng) | 滿城士女慶喧闐，秋曹卿亞成姻婭。 |
| 43 | `VPO_02 L1437` | `khanh` | `406→408` | `PA_LEN_MISMATCH(7!=12), LOW_PHONETIC_CONF(0.09)` | Lỗi thực chất (dính PA câu trước) | PA dính trọn câu trước 'Đào nguyên ức cố nhân' | 琚璜韻在瑤臺迥， |
| 44 | `VPO_02 L1638` | `khanh` | `444→448` | `EMPTY_PHIEN_AM, PA_LEN_MISMATCH(22!=0), LOW_PHONETIC_CONF(0.00)` | Khuyết Phiên âm (nguồn/OCR) | Cột Phiên âm trống; Hán và Dịch nghĩa câu văn dài khớp | 嗟夫，古人不見，樂意難忘，苟志慮之獨專，冀精神之遙契。 |
| 45 | `VPO_03 L2972` | `khanh` | `326→339` | `LOW_PHONETIC_CONF(0.18)` | Nhiễu OCR cột nguồn (khớp câu) | Hán vỡ '燙樓蘆'<-'棲蘆'; PA/Nghĩa khớp | 鈍鳥燙樓蘆 |
| 46 | `VPO_03 L3059` | `khanh` | `329→343` | `PA_LEN_MISMATCH(14!=17), LOW_PHONETIC_CONF(0.07)` | Lỗi thực chất (Hán OCR vỡ nặng) | Hán PDF 329 vỡ OCR nặng nhiều chữ ngoài dải Batch B1 | 與長老養修變寬家俱不產樓飾便 |
| 47 | `VPO_03 L3076` | `khanh` | `330→345` | `PA_LEN_MISMATCH(2!=1)` | Lỗi thực chất (lệch ranh giới) | Hán '師公' nhưng PA là 'lễ' và Nghĩa là 'Sư nói' | 師公 |
| 48 | `VPO_03 L3080` | `khanh` | `331→337` | `PA_LEN_MISMATCH(9!=15), LOW_PHONETIC_CONF(0.07)` | Lỗi thực chất (lệch ranh giới) | Hán 9 chữ lẫn ranh giới với PA 15 tiếng | 師打之僧亦打師飾河 |
| 49 | `VPO_03 L3084` | `khanh` | `331→344` | `LOW_PHONETIC_CONF(0.10), LENGTH_RATIO(9.33, han=3, viet=28)` | Lỗi thực chất (lệch ranh giới) | Hán 3 chữ '頌宋六' bị dồn 4 câu thơ/nghĩa lục bát (tỉ lệ 9,33) | 頌宋六 |
| 50 | `VPO_03 L3104` | `khanh` | `352→352` | `PA_LEN_MISMATCH(21!=20)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa khớp (21 chữ); PA thiếu 1 tiếng 'chi' | 觀史至我越無主之時，為北人刺史之無清行者所困。 |
| 51 | `VPO_03 L3369` | `khanh` | `404→405` | `PA_LEN_MISMATCH(5!=49), LOW_PHONETIC_CONF(0.01), LENGTH_RATIO(16.60, han=5, viet=83)` | Lỗi thực chất (lệch ranh giới) | Hán 5 chữ '彈不琴無出' dồn cả bài thơ 8 câu (tỉ lệ 16,60) | 彈不琴無出 |
| 52 | `VPO_03 L3457` | `khanh` | `425→425` | `PA_LEN_MISMATCH(7!=14), LOW_PHONETIC_CONF(0.03)` | Lỗi thực chất (dính PA câu trước) | PA dính câu trước 'Chỉ xích hoàng hoa vạn lý hành' | 北闕衣冠争祖道 |
| 53 | `VPO_03 L3650` | `khanh` | `441→446` | `PA_LEN_MISMATCH(14!=15)` | Nhiễu OCR cột nguồn (khớp câu) | Hán thiếu 1 chữ '葬'; PA và Nghĩa khớp đủ | 舆隆元年四月十一日。之年月日也。 |
| 54 | `VPO_03 L3959` | `khanh` | `558→558` | `PA_LEN_MISMATCH(4!=7), LOW_PHONETIC_CONF(0.06)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt 3 chữ '雲南塞'; PA/Nghĩa/Thơ khớp đủ | 勢壓外城 |
| 55 | `VPO_03 L4025` | `khanh` | `574→574` | `PA_LEN_MISMATCH(6!=7)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt chữ '三'; PA/Nghĩa/Thơ khớp đủ | 合成天下奇絕 |
| 56 | `VPO_03 L4176` | `khanh` | `597→598` | `NUMBER_MISMATCH(三,四)` | Cờ giả / hợp lệ | Dóng khớp; số đếm '三/五/四' dịch chữ Việt bị lỗi OCR nên báo giả | 三吉五四。 |
| 57 | `VPO_03 L4268` | `khanh` | `615→615` | `PA_LEN_MISMATCH(6!=7)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt chữ cuối '旬'; PA/Nghĩa/Thơ đủ | 王京歸棹已兼 |
| 58 | `VPO_03 L4271` | `khanh` | `616→616` | `PA_LEN_MISMATCH(6!=7), LOW_PHONETIC_CONF(0.10)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt chữ đầu '清'; PA/Nghĩa/Thơ đủ | 樽傾尽送餘曛 |
| 59 | `VPO_03 L4290` | `khanh` | `619→620` | `PA_LEN_MISMATCH(5!=6), LOW_PHONETIC_CONF(0.15)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt chữ '多'; PA/Nghĩa/Thơ đủ | 幾磊塊胸中 |
| 60 | `VPO_03 L4381` | `khanh` | `624→626` | `LENGTH_RATIO(0.63, han=38, viet=24)` | Cờ giả / hợp lệ | Văn bia khắc mòn nhiều chữ '口口口', Hán–PA–Nghĩa dóng khớp | 就石棟口口口口口口口鑄造洪鍾一口供養口口口口口口口于以報… |
| 61 | `VPO_03 L4388` | `khanh` | `624→629` | `PA_LEN_MISMATCH(7!=8), LOW_PHONETIC_CONF(0.08)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt chữ đầu '消'; PA và Nghĩa khớp đủ | 歿後無邊之業垢。 |
| 62 | `VPO_03 L4438` | `khanh` | `632→636` | `PA_LEN_MISMATCH(8!=7)` | Nhiễu OCR cột nguồn (khớp câu) | Hán–Nghĩa khớp; PA nhận nhầm chữ 'Lỗ' thành '13' | 及虜退。上回銮京闕。 |
| 63 | `VPO_01 L972` | `kin` | `328→328` | `NUMBER_MISMATCH(四)` | Cờ giả / hợp lệ | Dóng khớp; '四' dịch là 'bốn' (OCR PA/Nghĩa 'bồn') | 詩四絕治渝雅愛 |
| 64 | `VPO_02 L1665` | `kin` | `445→452` | `EMPTY_PHIEN_AM, PA_LEN_MISMATCH(13!=0), LOW_PHONETIC_CONF(0.00)` | Khuyết Phiên âm (nguồn/OCR) | Cột Phiên âm trống; Hán và Dịch nghĩa khớp câu | 既不僭差，以斯翼主樂府之爲星， |
| 65 | `VPO_03 L4763` | `kin` | `662→665` | `NUMBER_MISMATCH(四)` | Cờ giả / hợp lệ | Dóng khớp; '四量心' đọc 'tứ lượng tâm' (OCR 'từ') | 於四量心。 |
| 66 | `VPO_03 L4963` | `kin` | `682→682` | `PA_LEN_MISMATCH(6!=7), LOW_PHONETIC_CONF(0.03)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt chữ đầu '一'; PA/Nghĩa/Thơ đủ | 葉扁舟湖海客 |
| 67 | `VPO_03 L4966` | `kin` | `682→682` | `PA_LEN_MISMATCH(8!=7)` | Nhiễu OCR cột nguồn (khớp câu) | Hán '鷗' bị tách thành '區鳥' (8 vs 7); 4 cột khớp | 江水連天一區鳥白 |
| 68 | `VPO_03 L5116` | `kin` | `722→725` | `LENGTH_RATIO(8.00, han=4, viet=32)` | Lỗi thực chất (lệch ranh giới) | Hán 4 chữ '臣道子道。' bị dồn nhiều câu Nghĩa (32 tiếng) | 臣道子道。 |
| 69 | `VPO_03 L5366` | `kin` | `761→762` | `PA_LEN_MISMATCH(7!=5), LOW_PHONETIC_CONF(0.10)` | Lỗi thực chất (thiếu Phiên âm vế đầu) | Hán 7 chữ '至靈論交如故舊', PA thiếu 2 chữ đầu 'Chí Linh' | 至靈論交如故舊 |
| 70 | `VPO_03 L5435` | `kin` | `781→781` | `PA_LEN_MISMATCH(6!=7), LOW_PHONETIC_CONF(0.03)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt chữ đầu '夕'; PA/Nghĩa/Thơ đủ | 陽樹下暫維舟 |
| 71 | `VPO_03 L5492` | `kin` | `792→792` | `PA_LEN_MISMATCH(6!=11), LOW_PHONETIC_CONF(0.10)` | Lỗi thực chất (lệch ranh giới) | Hán '成不言...' thiếu vế, PA/Nghĩa dồn thêm 'Thành nhân tam thập niên' | 成不言恍若醒 |
| 72 | `VPO_03 L5514` | `kin` | `798→798` | `PA_LEN_MISMATCH(6!=7), LOW_PHONETIC_CONF(0.03), NUMBER_MISMATCH(八)` | Nhiễu OCR cột nguồn (khớp câu) | Hán '此翁' OCR nhầm thành '八'; PA/Nghĩa/Thơ đủ | 八鍊得心如失 |
| 73 | `VPO_03 L5552` | `kin` | `803→804` | `PA_LEN_MISMATCH(4!=7), LOW_PHONETIC_CONF(0.03)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt 3 chữ đầu '化作甘'; PA/Nghĩa/Thơ đủ | 霖满世間 |
| 74 | `VPO_03 L5555` | `kin` | `805→805` | `PA_LEN_MISMATCH(6!=7), LOW_PHONETIC_CONF(0.21)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt '金' & nhầm '覺'->'手'; PA/Nghĩa/Thơ đủ | 手皇縷得人傳 |
| 75 | `VPO_03 L5574` | `kin` | `808→809` | `PA_LEN_MISMATCH(4!=8), LOW_PHONETIC_CONF(0.03)` | Lỗi thực chất (lệch ranh giới) | Hán '音前究不' vỡ & PA dính 2 vế 8 tiếng | 音前究不 |
| 76 | `VPO_03 L5591` | `kin` | `808→808` | `PA_LEN_MISMATCH(4!=8), LOW_PHONETIC_CONF(0.03)` | Lỗi thực chất (dính PA câu trước) | Hán rớt '葛', PA dính thêm 3 chữ câu trước 'phục thùy truyền' | 藤亦不少 |
| 77 | `VPO_03 L5660` | `kin` | `825→825` | `PA_LEN_MISMATCH(6!=7), LOW_PHONETIC_CONF(0.06)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt chữ đầu '慚'; PA/Nghĩa/Thơ đủ | 愧雲山遶夢遊 |
| 78 | `VPO_03 L5782` | `kin` | `850→850` | `PA_LEN_MISMATCH(4!=5), LOW_PHONETIC_CONF(0.09)` | Nhiễu OCR cột nguồn (khớp câu) | Hán vỡ thứ tự chữ '樵歌隔岸聞'; PA/Nghĩa/Thơ đủ | 樵可歌隔 |
| 79 | `VPO_03 L5789` | `kin` | `851→851` | `PA_LEN_MISMATCH(3!=5)` | Nhiễu OCR cột nguồn (khớp câu) | Hán rớt 2 chữ '罷/波'; PA/Nghĩa/Thơ đủ | 棹破晴 |

## 3. Xác nhận đối soát chéo thủ công (4 thành viên)

| Thành viên | Phần mẫu kiểm tra | Đã đối soát bản in gốc? | Chữ ký / Ghi chú ngày |
| :--- | :--- | :---: | :--- |
| Phạm Chấn Khoa (`khoa`) | 100 dòng (`#1–#15` có cờ) | [ ] Chưa xác nhận tay (AI + script đã rà) | |
| Trần Trung Hiếu (`hieu`) | 100 dòng (`#16–#40` có cờ) | [ ] Chưa xác nhận tay (AI + script đã rà) | |
| Lê Gia Khánh (`khanh`) | 100 dòng (`#41–#62` có cờ) | [ ] Chưa xác nhận tay (AI + script đã rà) | |
| Cái Hoàng Bảo Kin (`kin`) | 100 dòng (`#63–#79` có cờ) | [ ] Chưa xác nhận tay (AI + script đã rà) | |
