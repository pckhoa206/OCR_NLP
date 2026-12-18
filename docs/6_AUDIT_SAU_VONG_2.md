# Kiểm toán lỗi tồn đọng sau Vòng 2 (`tools/detect_drift.py`)

Báo cáo tự động quét 5 nhóm lỗi tiềm ẩn trên toàn bộ ngữ liệu sau vòng 2:

| Cuốn | Dòng nội dung | Cờ lệch Hán–Âm | Cụm lệch Hán–Âm (≥3) | Dồn vần/dịch (Type C) | Lọt tiểu sử/chú thích (Type B) | Hán vỡ/ngắn ≤2 chữ | Lỗi ranh trang VPO_02 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `VPO_01` | 1152 | 21 | 0 | 0 | 0 | 0 | 0 |
| `VPO_02` | 2075 | 36 | 0 | 0 | 0 | 1 | 0 |
| `VPO_03` | 5724 | 92 | 0 | 0 | 0 | 18 | 0 |
| **Tổng** | 8951 | 149 | 0 | 0 | 0 | 19 | 0 |

## Chi tiết mẫu cần kiểm tra

### `VPO_01`

### `VPO_02`
- **Hán vỡ/ngắn ≤ 2 chữ nhưng Việt dài (1 ca)**:
  - STT `1870` (PDF 483, `kin`): Hán=`識得，` | ĐN=`Biết được [khuôn mặt của gió đông].`

### `VPO_03`
- **Hán vỡ/ngắn ≤ 2 chữ nhưng Việt dài (18 ca)**:
  - STT `3954` (PDF 483, `khanh`): Hán=`胎在` | ĐN=`Nhìn lại thấy ở phía trước.`
  - STT `3955` (PDF 483, `khanh`): Hán=`之` | ĐN=`Cái đó gọi là`
  - STT `4091` (PDF 557, `khanh`): Hán=`處` | ĐN=`Kẻ học trò yếu đuổi không có ước vọng gì.`
  - STT `4144` (PDF 571, `khanh`): Hán=`問` | ĐN=``
  - STT `4212` (PDF 583, `khanh`): Hán=`郎` | ĐN=`Đề lại được tiết tháo trang nghĩa cùng trời đất,`
  - STT `4364` (PDF 609, `khanh`): Hán=`清` | ĐN=`Trong ao bến quán Tân-ancò năn, cỏ lác mọc.`
  - STT `4378` (PDF 611, `khanh`): Hán=`結煙` | ĐN=`Mây ngàn lẫn với khỏi lam chướng`
  - STT `4394` (PDF 614, `khanh`): Hán=`紫` | ĐN=`Cho nên giấc mộng về cử vương vấn mãi. Chim kêu kh`
  - STT `4399` (PDF 614, `khanh`): Hán=`紅` | ĐN=`Lá đỏ rơi đầy thành ven sông.`
  - STT `4716` (PDF 652, `kin`): Hán=`招香。` | ĐN=`Người bèn thắp hương khấn.`

