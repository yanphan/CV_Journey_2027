---
slug: tuan-01-ke-hoach
title: "Tuần 1: Ảnh là ma trận (kế hoạch)"
type: tuan
week: 1
date: 2026-12-03
tags: [opencv, numpy]
summary: 03–13/12/2026. Hiểu ảnh là mảng số có shape, dtype, dải giá trị, và tránh 6 bẫy kinh điển.
---

Kế hoạch chi tiết từng buổi nằm trong `notebooks/tuan-01/README.md`. Trang này sẽ được thay bằng **tổng kết tuần 1** vào Chủ Nhật 13/12.

## Phải trả lời được

1. Vì sao `np.uint8(200) + np.uint8(100)` ra 44, còn `cv2.add` ra 255?
2. Vì sao ảnh đọc bằng OpenCV, hiển thị bằng matplotlib thì bị lệch màu?

## 6 bẫy của tuần

| Bẫy | Thí nghiệm |
|---|---|
| Tràn số uint8 | TN6 |
| BGR vs RGB | TN4, TN5 |
| (x, y) vs (row, col) | TN3, TN10 |
| View vs copy | TN9 |
| `imread` trả về `None` không báo lỗi | TN2 |
| Float không chia 255 | TN7 |
