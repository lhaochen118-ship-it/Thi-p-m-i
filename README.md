# Thiệp mời Lễ tốt nghiệp – Nhật Long

Thiệp mời online cho Lễ tốt nghiệp của Nhật Long, Trường Đại học Khoa học Tự nhiên – ĐHQG-HCM.
Chủ Nhật 06/12/2026 · 15:00 – 16:00 · Giảng đường 1, 227 Nguyễn Văn Cừ, Phường Chợ Quán, TP.HCM.

## Các file

| File | Nội dung |
| --- | --- |
| `index.html` | Thiệp mời: phong thư dấu sáp → 6 trang lật ngang (Bìa, Thư mời, Thời gian, Địa điểm, Liên hệ, Hẹn gặp lại). Pháo hoa và mũ cử nhân tự tung ở trang bìa và trang cuối |
| `tao-thiep.py`, `khach.txt` | Tạo hàng loạt thiệp có tên người nhận |
| `bai-do-xe.html` | Trang "Xem chỗ gửi xe": danh sách 4 bãi đỗ xe, mỗi bãi có nút chỉ đường Google Maps |
| `config.js` | **Toàn bộ thông tin trên thiệp.** Chỉ cần sửa file này, cả 2 trang tự cập nhật |
| `assets/` | Ảnh tốt nghiệp của Long (bản cắt dọc cho bìa, bản ngang cho thư mời), logo trường KHTN |

## Thiệp riêng cho từng khách

1. Ghi tên người nhận vào `khach.txt`, mỗi dòng một tên (ví dụ `Thầy Minh`, `Chị Hà`).
2. Chạy `python3 tao-thiep.py`.
3. Mỗi khách có một thư mục riêng, link có tên người đó:
   `https://lhaochen118-ship-it.github.io/nhatlong-graduation/thay-minh/`.
   Danh sách tên ↔ link nằm trong `danh-sach-thiep.txt`.

Link gốc (không có tên) gọi khách là "bạn". Sửa `index.html` hoặc `config.js` xong thì chạy lại bước 2.

## Sửa thông tin

Mở `config.js`:

- `graduate`: tên, `cohort` (khóa, ví dụ K22), `major` (ngành), ảnh, số điện thoại.

- `event`: ngày (`YYYY-MM-DD`), giờ bắt đầu/kết thúc, giảng đường, địa chỉ, `mapUrl` (link Google Maps).
- `message`: lời nhắn trong thư, mỗi đoạn là một dòng. `{khach}` được thay bằng tên người nhận.
- `parking`: 4 bãi đỗ xe. Mỗi bãi có `name`, `where` (địa chỉ ngắn), `mapUrl` (dán link Google Maps
  của bãi), `vehicles` (ví dụ `["Xe máy", "Ô tô"]`), `note` (giá, giờ mở cửa…). Bãi nào chưa có
  link thì trang hiện số điện thoại của Long để khách hỏi đường.

## Xem thử trên máy

Mở `index.html` bằng trình duyệt là xem được. Muốn phong thư hiện lại sau khi đã mở, đóng tab và mở lại.

## Đưa lên mạng bằng GitHub Pages

Repo → **Settings → Pages** → *Source: Deploy from a branch* → chọn nhánh chứa thiệp, thư mục `/ (root)` → **Save**.
Sau khoảng 1 phút thiệp có địa chỉ dạng `https://lhaochen118-ship-it.github.io/nhatlong-graduation/`.
