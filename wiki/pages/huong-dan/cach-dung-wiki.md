---
slug: cach-dung-wiki
title: Cách dùng sổ tay này
type: huong-dan
date: 2026-12-03
tags: [huong-dan]
summary: Wiki tự cập nhật sau mỗi buổi học. Bạn chỉ cần nói "kết thúc ngày".
---

## Quy trình mỗi ngày

1. Học như bình thường, ở Claude app (Project **CV Mastery**) hoặc trong VS Code.
2. Học xong, gõ **kết thúc ngày**.
3. Claude hỏi lại bạn 2–3 câu (explain-back), rồi ghi vào wiki:
   - một trang **Nhật ký ngày**: hôm nay học gì, dự đoán đúng/sai, lỗi gặp phải, việc ngày mai;
   - mỗi khái niệm mới là một trang **Khái niệm** theo Thẻ bản chất, có mục *Tự kiểm tra* để ôn;
   - khái niệm đã có thì **cập nhật** trang cũ, không tạo trang trùng.
4. Mở `wiki/index.html` (double-click) để xem.

> [!tip] Học ở Claude app thì sao?
> Nếu Claude app truy cập được máy bạn, nó ghi thẳng vào `wiki/inbox/`. Nếu không, nó tạo một file `ngay-YYYY-MM-DD.md` để bạn tải về, thả vào `wiki/inbox/`, rồi double-click `cap-nhat-wiki.bat`.

## Các phím tắt

| Phím | Tác dụng |
|---|---|
| `Ctrl K` hoặc `/` | Tìm kiếm (gõ không dấu cũng được) |
| `↑` `↓` `Enter` | Chọn kết quả tìm kiếm |
| `Esc` | Đóng ô tìm kiếm |

## Cấu trúc thư mục

```plaintext
wiki/
├── index.html          ← mở file này
├── cap-nhat-wiki.bat   ← chạy build và mở wiki
├── build.py            ← gom pages/ thành data.js
├── data.js             ← được tạo tự động, đừng sửa tay
├── inbox/              ← thả file "gói ngày" vào đây
└── pages/
    ├── khai-niem/      ← mỗi khái niệm một file
    ├── ngay/           ← nhật ký từng ngày
    ├── tuan/           ← tổng kết tuần
    └── huong-dan/
```

Muốn sửa một trang? Mở file `.md` trong `pages/`, sửa, rồi chạy lại `cap-nhat-wiki.bat`.

Xem cấu trúc của một trang khái niệm ở [[mau-trang-khai-niem]].
