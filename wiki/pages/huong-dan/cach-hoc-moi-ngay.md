---
slug: cach-hoc-moi-ngay
title: Cách học mỗi ngày
type: huong-dan
date: 2026-12-03
tags: [huong-dan]
summary: Một buổi 60–120 phút gồm 4 bước, kèm bản rút gọn cho ngày bận.
---

## Trước khi bắt đầu (2 phút)

Mở 3 thứ:
- **VS Code** với thư mục `D:\Study\CV_Journey_2027`
- **Claude app**, Project **CV Mastery**, mở một chat mới đặt tên kiểu "Buổi 2: Ảnh số là gì"
- **Wiki** `wiki\index.html`

> [!tip] Mỗi buổi một chat mới
> Chat ngắn thì Claude trả lời chính xác hơn. Kiến thức cũ không mất, vì nó đã nằm trong lộ trình, kế hoạch tuần và wiki.

## Bước 1: Khởi động (10 phút)

1. Vào wiki, bấm **Ôn tập**, làm hết các thẻ đến hạn. Tự trả lời trong đầu trước rồi mới xem đáp án.
2. Trong chat mới của Claude app, gõ **hôm nay học gì**. Claude sẽ xác định bạn đang ở buổi nào, rồi hỏi lại 1–2 câu của buổi trước.

## Bước 2: Hiểu lý thuyết (15–30 phút), ở Claude app

1. Đọc hoặc xem đúng phần nguồn ghi trong kế hoạch của buổi.
2. Gõ `học: <chủ đề>`. Claude sẽ hỏi bạn trước khi giảng. Hãy cố trả lời, sai cũng được, vì chỗ sai chính là chỗ cần học.
3. Chưa xin code ở bước này. Mục tiêu là trả lời được 3 câu đầu của Thẻ bản chất: vấn đề gì, dữ liệu trước/sau ra sao, có cách nào khác.

## Bước 3: Thực hành (30–45 phút), ở VS Code

Với mỗi thí nghiệm trong notebook:

> [!du-doan] 4 ô bắt buộc
> **Dự đoán** (viết trước) → **Code** (tự gõ) → **Kết quả thật** → **Vì sao** (đúng/sai so với dự đoán)

- Bị kẹt? Hỏi Claude Code theo thứ tự: *"gợi ý mức 1"* (câu hỏi định hướng) → *"mức 2"* (tên hàm/khái niệm) → *"mức 3"* (pseudo-code). Cố ít nhất 5 phút trước khi xin mức tiếp theo.
- Code xong, gõ **review**. Claude chỉ ra lỗi và hỏi lại chứ không sửa hộ.

> [!bay] Luật vàng
> Không dán code AI viết vào notebook khi bạn chưa giải thích được từng dòng của nó.

## Bước 4: Kết thúc (10–15 phút)

1. Gõ **kết thúc ngày**, mỗi ngày chỉ gõ **một lần**, ở nơi bạn học nhiều nhất hôm đó:
   - học chủ yếu lý thuyết → gõ ở **Claude app**
   - code nhiều → gõ ở **VS Code**
2. Trả lời 2–3 câu explain-back. Câu trả lời của bạn sẽ thành phần "Giải thích 2 phút" trong wiki.
3. Mở wiki xem trang mới. Chỗ nào chưa đúng ý thì sửa file `.md`, rồi chạy `cap-nhat-wiki.bat`.
4. Trong VS Code: **commit + push** lên GitHub (ví dụ `git commit -m "tuan 1 - buoi 2: anh so"`).

## Chủ Nhật

- Gõ `tổng kết tuần N`: Claude chấm 2 câu "Phải trả lời được", và wiki có thêm trang tổng kết tuần.
- Nhờ Claude chi tiết hóa tuần sau, dựa trên những gì tuần này còn yếu.

## Ngày bận (chỉ có 20 phút)

Ôn thẻ trong wiki (10 phút) + làm **một** thí nghiệm nhỏ (10 phút). Không cần gõ "kết thúc ngày".

## Ngày lỡ không học

Không học bù gấp đôi. Hôm sau học tiếp buổi kế. Nếu chậm quá 3 buổi, nhờ Claude điều chỉnh kế hoạch tuần (cắt phần phụ, giữ phần bản chất).
