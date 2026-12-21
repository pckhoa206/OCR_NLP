# Kiểm toán lỗi tồn đọng toàn cục sau Vòng 4 (`tools/detect_drift.py`)

Báo cáo tự động quét 5 nhóm lỗi tiềm ẩn trên toàn bộ ngữ liệu sau vòng 4:

| Cuốn | Dòng nội dung | Cờ lệch Hán–Âm | Cụm lệch Hán–Âm (≥3) | Dồn vần/dịch (Type C) | Lọt tiểu sử/chú thích (Type B) | Hán vỡ/ngắn ≤2 chữ | Lỗi ranh trang VPO_02 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `VPO_01` | 1152 | 0 | 0 | 0 | 0 | 0 | 0 |
| `VPO_02` | 2075 | 30 | 0 | 0 | 0 | 1 | 0 |
| `VPO_03` | 5728 | 10 | 0 | 0 | 0 | 1 | 0 |
| **Tổng** | 8955 | 40 | 0 | 0 | 0 | 2 | 0 |

## Chi tiết mẫu cần kiểm tra

### `VPO_01`

### `VPO_02`
- **Hán vỡ/ngắn ≤ 2 chữ nhưng Việt dài (1 ca)**:
  - STT `1870` (PDF 483, `kin`): Hán=`識得，` | ĐN=`Biết được [khuôn mặt của gió đông].`

### `VPO_03`
- **Hán vỡ/ngắn ≤ 2 chữ nhưng Việt dài (1 ca)**:
  - STT `4720` (PDF 652, `kin`): Hán=`拈香。` | ĐN=`Người bèn thắp hương khấn.`

