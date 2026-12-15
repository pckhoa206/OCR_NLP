# Kiểm toán lỗi tồn đọng sau Vòng 2 (`tools/detect_drift.py`)

Báo cáo tự động quét 5 nhóm lỗi tiềm ẩn trên toàn bộ ngữ liệu sau vòng 2:

| Cuốn | Dòng nội dung | Cờ lệch Hán–Âm | Cụm lệch Hán–Âm (≥3) | Dồn vần/dịch (Type C) | Lọt tiểu sử/chú thích (Type B) | Hán vỡ/ngắn ≤2 chữ | Lỗi ranh trang VPO_02 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `VPO_01` | 1148 | 35 | 0 | 0 | 0 | 0 | 0 |
| `VPO_02` | 2032 | 85 | 0 | 0 | 0 | 1 | 0 |
| `VPO_03` | 5545 | 212 | 0 | 0 | 0 | 31 | 0 |
| **Tổng** | 8725 | 332 | 0 | 0 | 0 | 32 | 0 |

## Chi tiết mẫu cần kiểm tra

### `VPO_01`

### `VPO_02`
- **Hán vỡ/ngắn ≤ 2 chữ nhưng Việt dài (1 ca)**:
  - STT `1829` (PDF 483, `kin`): Hán=`識得，` | ĐN=`Biết được [khuôn mặt của gió đông].`

### `VPO_03`
- **Hán vỡ/ngắn ≤ 2 chữ nhưng Việt dài (31 ca)**:
  - STT `505` (PDF 69, `khoa`): Hán=`婆。` | ĐN=`Có gải đã múa thướt tha giữa sóng;`
  - STT `897` (PDF 101, `khoa`): Hán=`如何。` | ĐN=`- Đức Thế Tôn chưa rời Đàu-suất đã giáng xuống vươ`
  - STT `3819` (PDF 483, `khanh`): Hán=`胎在` | ĐN=`Nhìn lại thấy ở phía trước.`
  - STT `3820` (PDF 483, `khanh`): Hán=`之` | ĐN=`Cái đó gọi là`
  - STT `3955` (PDF 557, `khanh`): Hán=`處` | ĐN=`Kẻ học trò yếu đuổi không có ước vọng gì.`
  - STT `4006` (PDF 571, `khanh`): Hán=`問` | ĐN=``
  - STT `4054` (PDF 579, `khanh`): Hán=`分舊` | ĐN=`Vốn xưa vẫn thế, Là chủ của vũ trụ bao la.`
  - STT `4072` (PDF 583, `khanh`): Hán=`郎` | ĐN=`Đề lại được tiết tháo trang nghĩa cùng trời đất,`
  - STT `4224` (PDF 609, `khanh`): Hán=`清` | ĐN=`Trong ao bến quán Tân-ancò năn, cỏ lác mọc.`
  - STT `4238` (PDF 611, `khanh`): Hán=`結煙` | ĐN=`Mây ngàn lẫn với khỏi lam chướng`

