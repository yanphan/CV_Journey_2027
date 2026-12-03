# Tuần 1 (03–13/12/2026): Ảnh là ma trận

> Bắt đầu sớm hơn lộ trình 4 ngày (03/12 thay vì 07/12). Tuần 2 vẫn bắt đầu thứ Hai 14/12. Phần dư được dùng cho setup và một buổi làm video.

## Mục tiêu của tuần
Hiểu một bức ảnh trong máy tính **thật ra là gì** (một mảng số có shape, dtype và dải giá trị), và tránh được 6 bẫy kinh điển mà người mới hay dính: tràn uint8, BGR/RGB, (x,y) vs (row,col), view vs copy, imread trả về None, float không chia 255.

**3 mạch của tuần:**
- **Lý thuyết:** lấy mẫu (sampling) và lượng tử hóa (quantization), không gian màu, hệ tọa độ ảnh.
- **Code (học trong lúc làm):** NumPy indexing/slicing/broadcasting/dtype, cv2.imread/imshow/cvtColor/resize/VideoCapture, Git.
- **Project:** repo lên GitHub; ảnh/video tự chụp đầu tiên (dùng cho baseline đếm xe tuần 4 và kata biển số tuần 2).

## Phải trả lời được (cuối tuần, không nhìn tài liệu)
1. Vì sao `np.uint8(200) + np.uint8(100)` ra **44**, còn `cv2.add` ra **255**? Trong xử lý ảnh, khi nào muốn cách nào?
2. Vì sao ảnh đọc bằng OpenCV, hiển thị bằng matplotlib thì bị lệch màu (da người xanh lè)?

## Tiêu chí "xong tuần"
- [ ] Repo `CV_Journey_2027` đã lên GitHub (public), có ≥5 commit
- [ ] `thi-nghiem.ipynb` có đủ 10 thí nghiệm, **mỗi thí nghiệm có ô "Dự đoán" viết TRƯỚC khi chạy**
- [ ] 3 Thẻ bản chất trong `notes/`: `anh-so-la-gi.md`, `dtype-va-dai-gia-tri.md`, `mau-va-toa-do.md`
- [ ] ≥15 thẻ Anki
- [ ] Script `video_roi.py` chạy được với webcam hoặc video điện thoại
- [ ] ≥20 ảnh tự chụp (xe, biển số, bãi xe) trong `assets/images/tu-chup/` (thư mục này đã nằm trong `.gitignore`, không public)
- [ ] Nhật ký cho mỗi buổi đã học trong `learning-log/`

## Nguồn của tuần
- Szeliski, *Computer Vision: A&A* 2nd ed. (PDF miễn phí: https://szeliski.org/Book/): mục **2.3** (The digital camera: sampling, color) đọc lướt, mục **3.1** (Point operators) đọc phần đầu.
- CS231n Python/NumPy tutorial: https://cs231n.github.io/python-numpy-tutorial/ (chỉ phần **Numpy**: Arrays, Array indexing, Datatypes, Broadcasting).
- OpenCV docs, phần Core Operations và Changing Colorspaces: https://docs.opencv.org/

---

## Lịch từng buổi (60–90 phút/buổi)

Mỗi buổi gồm 3 phần: **10 phút ôn** (nhờ Claude app hỏi lại kiến thức hôm trước) → **phần chính** → **10 phút nhật ký** (gõ `nhật ký` trong VS Code).
Học khái niệm ở **Claude app** (Project CV Mastery). Tự code ở **VS Code**, xong gõ `review`.

### Buổi 1: Thứ Năm 03/12, Setup (60–75')
- Mở `D:\Study\CV_Journey_2027` trong VS Code, chọn interpreter `.venv`, chạy `pip install -r requirements.txt`.
- Kiểm tra: `python -c "import cv2, numpy; print(cv2.__version__, numpy.__version__)"`.
- Cài extension **Claude Code** và đăng nhập. Gõ thử: "đọc CLAUDE.md và cho mình biết luật chơi".
- Git: `git init`, tạo repo **public** `CV_Journey_2027` trên GitHub, commit đầu "khởi tạo", push. Nhớ kiểm tra `.venv` và `_luu-tru-ban-cu` **không** bị đẩy lên.
- Cài **Anki** (desktop + điện thoại), tạo deck `CV`.
- Tạo `notebooks/tuan-01/thi-nghiem.ipynb` trống.
- ✅ Xong khi: repo đã lên GitHub, import chạy được.

### Buổi 2: Thứ Sáu 04/12, Ảnh số là gì? (lý thuyết)
- Đọc Szeliski 2.3 (lướt) + 3.1 (đầu). Đọc để trả lời câu hỏi: "camera biến ánh sáng thành con số qua những bước nào?"
- Hỏi Claude app: `học: lấy mẫu và lượng tử hóa trong ảnh số`.
- **TN1:** đọc `assets/images/sample.jpg` bằng `cv2.imread`, rồi bằng `cv2.imread(..., cv2.IMREAD_GRAYSCALE)`. *Dự đoán trước:* shape, dtype, min, max của mỗi cái.
- Tự tạo ảnh từ số: `np.zeros((100, 300), np.uint8)` rồi tô một dải gradient đen → trắng bằng `np.linspace`. Hiển thị.
- Viết nháp Thẻ bản chất #1 `anh-so-la-gi.md`.

### Buổi 3: Thứ Bảy 05/12, NumPy cho ảnh
- Làm CS231n tutorial phần Numpy, **gõ tay từng ví dụ**, không copy.
- **TN3:** lấy 1 pixel `img[50, 100]`. *Dự đoán:* được mấy số, theo thứ tự nào?
- **TN9:** cắt ROI `roi = img[100:200, 50:150]`, tô `roi[:] = 0`, rồi hiển thị **ảnh gốc**. *Dự đoán:* ảnh gốc có bị đen một góc không? Sau đó lặp lại với `.copy()`.
- Hỏi Claude: "view và copy trong NumPy khác nhau thế nào, vì sao NumPy mặc định trả về view?"

### Buổi 4: Chủ Nhật 06/12, dtype và dải giá trị
- **TN6:** `a = np.array([200], np.uint8)`; so sánh `a + 100`, `cv2.add(a, np.array([100], np.uint8))` và `a.astype(np.int16) + 100`. *Dự đoán trước* cả 3.
  Áp dụng lên ảnh: tăng sáng ảnh +100 bằng 2 cách, nhìn vùng trời/vùng sáng bị gì.
- **TN7:** `img.astype(np.float32)` (không chia 255), hiển thị bằng `cv2.imshow`. *Dự đoán:* thấy gì? Sau đó thử với `/ 255`.
- Viết Thẻ bản chất #2 `dtype-va-dai-gia-tri.md`. Trả lời được câu "Phải trả lời được" số 1.
- 15 phút cuối: gõ "tổng kết nửa tuần" với Claude app.

### Buổi 5: Thứ Hai 07/12, Màu
- **TN4:** hiển thị cùng một ảnh bằng `cv2.imshow` và `plt.imshow`. *Dự đoán:* có khác nhau không?
- **TN5:** đổi BGR → RGB bằng 3 cách: `cv2.cvtColor`, `img[..., ::-1]`, `cv2.split` + `cv2.merge`. Kiểm tra bằng `np.array_equal`.
  Bẫy nâng cao: vẽ `cv2.rectangle` lên kết quả của `img[..., ::-1]` → có lỗi gì? Hỏi Claude về "contiguous array / negative stride".
- **TN8:** ảnh xám bằng `img.mean(axis=2)` so với `cv2.cvtColor(..., COLOR_BGR2GRAY)`. Hai cái có bằng nhau không? Tìm hiểu vì sao trọng số là 0.299 / 0.587 / 0.114 (mắt người nhạy màu nào nhất?).
- Tách 3 kênh, hiển thị từng kênh dạng ảnh xám: kênh nào sáng nhất ở bầu trời, ở lá cây?
- Nháp Thẻ bản chất #3 `mau-va-toa-do.md` (phần màu). Trả lời được câu "Phải trả lời được" số 2.

### Buổi 6: Thứ Ba 08/12, Hệ tọa độ
- **TN10:** dùng ảnh **không vuông** (ví dụ 640×360). Gọi `cv2.resize(img, (200, 100))`. *Dự đoán:* `.shape` của kết quả là gì? Vì sao OpenCV nhận (width, height) mà `.shape` lại trả (height, width)?
- Vẽ `cv2.rectangle`, `cv2.circle`, `cv2.putText` tại tọa độ (x=100, y=50), rồi so với `img[50, 100]`.
- **TN2:** `cv2.imread("sai_duong_dan.jpg")` → có báo lỗi không? Rồi thử một file tên tiếng Việt có dấu (`ảnh xe.jpg`) trên Windows. Tìm cách đọc được (gợi ý: `np.fromfile` + `cv2.imdecode`). Từ đây tự viết hàm `doc_anh(path)` an toàn: báo lỗi rõ ràng thay vì im lặng trả `None`.
- Hoàn thiện Thẻ #3 (phần tọa độ).

### Buổi 7: Thứ Tư 09/12, Histogram (mở màn cho tuần 2)
- Vẽ histogram ảnh xám bằng `np.histogram` (tự làm), so với `cv2.calcHist`.
- Chụp 1 ảnh tối và 1 ảnh sáng. *Dự đoán:* histogram mỗi ảnh lệch về đâu?
- **Tự cài contrast stretching** (kéo giãn tuyến tính min-max về 0–255) bằng NumPy. Cẩn thận dtype (dùng ngay bài học buổi 4).
- Hỏi Claude: "phép biến đổi điểm (point operator) là gì, vì sao gọi là 'điểm'?"

### Buổi 8: Thứ Năm 10/12, Video
- Viết `video_roi.py`: mở webcam (`cv2.VideoCapture(0)`) hoặc một video quay bằng điện thoại, vẽ khung ROI cố định, hiển thị FPS, nhấn `q` để thoát.
- Thí nghiệm: đổi `cv2.waitKey(1)` thành `waitKey(0)` và `waitKey(100)`. *Dự đoán* trước mỗi lần.
- Câu hỏi bản chất: video = chuỗi ảnh, vậy FPS bị giới hạn bởi gì? (camera, decode, code xử lý, `waitKey`)
- Quay 2–3 video ngắn (30–60 giây) cảnh đường phố từ chỗ cao, giữ máy cố định. Đây là dữ liệu cho mini project 0b ở tuần 4.

### Buổi 9: Thứ Sáu 11/12, Kata + thu dữ liệu
- **Kata 30 phút, tắt AI:** từ trí nhớ, viết script đọc ảnh an toàn → in shape/dtype/min/max → đổi BGR→RGB → cắt ROI giữa ảnh → tăng sáng không bị tràn → hiển thị 4 ảnh cạnh nhau bằng matplotlib.
- Chụp ≥20 ảnh xe và biển số (biển trắng, biển vàng, gần, xa, nghiêng) cho kata tuần 2. Lưu vào `assets/images/tu-chup/`. Thư mục này đã nằm trong `.gitignore`, vì ảnh có biển số là dữ liệu nhạy cảm, không public.

### Buổi 10: Thứ Bảy 12/12, Hoàn thiện
- Dọn notebook: mỗi thí nghiệm có đủ 4 phần **Dự đoán → Code → Kết quả → Vì sao**.
- Hoàn thiện 3 Thẻ bản chất. Mỗi thẻ tạo 5 thẻ Anki (≥15 thẻ).
- Commit + push. Cập nhật mục "Những điều mình đã hiểu bản chất" trong README.

### Buổi 11: Chủ Nhật 13/12, Tổng kết (45–60')
- Trong Claude app gõ `tổng kết tuần 1`: trả lời 2 câu "Phải trả lời được" **bằng lời của mình**, Claude chấm.
- Tự đánh dấu các tiêu chí "xong tuần" ở đầu file này; đánh [x] tuần 1 trong `lo-trinh-cv-48-tuan.md`.
- Nhờ Claude chi tiết hóa **tuần 2** (lọc ảnh, threshold, tự cài conv2d) dựa trên những gì tuần này còn yếu.

---

## Bảng 10 thí nghiệm (chép vào notebook)

| # | Thí nghiệm | Bẫy/bản chất kiểm tra | Buổi |
|---|---|---|---|
| 1 | imread màu vs xám: shape, dtype, min/max | Ảnh = mảng H×W×C, uint8 0–255 | 2 |
| 2 | imread sai đường dẫn / tên tiếng Việt | Trả `None` không báo lỗi; Unicode path trên Windows | 6 |
| 3 | Lấy 1 pixel `img[y, x]` | Thứ tự (row, col) và B-G-R | 3 |
| 4 | cv2.imshow vs plt.imshow | BGR vs RGB | 5 |
| 5 | 3 cách BGR→RGB + vẽ lên view `[..., ::-1]` | Negative stride, contiguous | 5 |
| 6 | 200 + 100 bằng numpy / cv2.add / int16 | Tràn số vòng (wrap-around) vs bão hòa (saturate) | 4 |
| 7 | float không chia 255 | Quy ước dải giá trị theo dtype | 4 |
| 8 | Xám = trung bình vs cvtColor | Trọng số cảm nhận màu của mắt người | 5 |
| 9 | Sửa ROI làm hỏng ảnh gốc | View vs copy | 3 |
| 10 | cv2.resize((w, h)) vs .shape (h, w) | Quy ước tọa độ OpenCV vs NumPy | 6 |

**Mẫu ô trong notebook:**
```
### TN6: Tràn số uint8
**Dự đoán (viết trước khi chạy):** ...
[code]
**Kết quả thật:** ...
**Vì sao (đúng/sai so với dự đoán):** ...
```
