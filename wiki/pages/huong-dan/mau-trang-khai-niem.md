---
slug: mau-trang-khai-niem
title: Mẫu một trang khái niệm
type: huong-dan
date: 2026-12-03
tags: [huong-dan]
summary: Khung chuẩn Claude dùng khi ghi một khái niệm mới, dựa trên Thẻ bản chất 5 câu.
---

Mỗi trang khái niệm đi theo **Thẻ bản chất**. Dưới đây là khung trang, kèm ví dụ minh họa (công thức softmax) để bạn thấy công thức, code và hộp ghi chú hiển thị ra sao.

## 1. Vấn đề nó giải quyết

Viết bằng lời của bạn: không có kỹ thuật này thì chuyện gì xảy ra?

## 2. Dữ liệu trước và sau

Shape, dtype, khoảng giá trị. Ví dụ softmax biến vector điểm số bất kỳ thành phân phối xác suất:

$$
\text{softmax}(z)_i = \frac{e^{z_i}}{\sum_j e^{z_j}}
$$

Đầu vào $z \in \mathbb{R}^K$ có thể âm hoặc rất lớn; đầu ra nằm trong $(0, 1)$ và tổng bằng 1.

## 3. Lựa chọn khác và đánh đổi

| Cách | Ưu | Nhược |
|---|---|---|
| Cách A | … | … |
| Cách B | … | … |

## 4. Thí nghiệm kiểm chứng

> [!du-doan]
> Viết dự đoán TRƯỚC khi chạy. Ví dụ: "Nếu cộng 1000 vào mọi phần tử của z, kết quả softmax không đổi."

```python
import numpy as np
z = np.array([1000.0, 1001.0, 1002.0])
print(np.exp(z) / np.exp(z).sum())          # tràn số → nan
z_on_dinh = z - z.max()                      # trừ max trước
print(np.exp(z_on_dinh) / np.exp(z_on_dinh).sum())
```

> [!bay]
> Ghi lại bẫy đã dính, kèm cách nhận ra nó.

> [!ban-chat]
> Một câu cốt lõi nhất, đọc lại là nhớ cả trang.

## 5. Giải thích trong 2 phút

Đoạn văn bạn tự viết (Claude không viết thay).

## Liên quan

Dùng `[[slug]]` để liên kết sang trang khác, ví dụ [[cach-dung-wiki]].

## Tự kiểm tra

- H: Vì sao trừ max không làm thay đổi kết quả softmax?
  Đ: Vì nhân cả tử và mẫu với cùng hằng số $e^{-\max z}$ thì phân số không đổi, nhưng số mũ lớn nhất giờ là $e^0 = 1$ nên không tràn.
- H: Đầu ra softmax có tổng bằng bao nhiêu, và mỗi phần tử nằm trong khoảng nào?
  Đ: Tổng bằng 1, mỗi phần tử nằm trong $(0, 1)$.
