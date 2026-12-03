# Lộ trình 48 tuần học Computer Vision (07/12/2026 → 07/11/2027)

**Phiên bản 2** (cập nhật 03/12/2026, sau nghiên cứu nguồn học, công cụ và JD tuyển dụng VN). Bản v1 nằm trong `_luu-tru-ban-cu/`.

**Người học:** SV năm 4 CNTT, Python cơ bản (học thêm trong lúc code), 1–2 giờ/ngày (8–12 giờ/tuần; tuần đệm 3–5 giờ).
**Mục tiêu:** Applied CV Engineer cấp fresher/intern tại VN. Học được code, làm project cho CV, và hiểu lý thuyết đến bản chất.
**Cách dùng:** đây là bản TỔNG QUAN theo tuần. Mỗi tuần được chi tiết hóa ngay trước khi bắt đầu, lưu ở `notebooks/tuan-XX/README.md`. Tuần xong thì đánh [x] ở cột Tuần.

**Project flagship (kiêm đồ án tốt nghiệp):** *VN Traffic & Parking Vision*: phát hiện, tracking, đếm phương tiện theo loại + đọc biển số VN 1–2 dòng, có deploy và demo.

---

## Luật chơi (giữ nguyên)

- **Thẻ bản chất 5 câu** cho mọi kỹ thuật: vấn đề → dữ liệu trước/sau → lựa chọn khác và đánh đổi → thí nghiệm kiểm chứng → giải thích 2 phút.
- **Đoán → Chạy → Giải thích:** ghi dự đoán trước mọi lần chạy. Đoán sai thì viết 1 câu giải thích vì sao.
- **Tự cài một lần** rồi mới dùng thư viện: conv2d, letterbox, softmax/CE, micrograd, IoU, NMS, mAP, Kalman/Hungarian, self-attention.
- **Claude gợi ý 3 mức:** (1) câu hỏi định hướng → (2) tên khái niệm/hàm → (3) pseudo-code. Không đưa code hoàn chỉnh cho các thuật toán "tự cài".
- **Explain-back** cuối buổi: mình giải thích, Claude chấm và hỏi vặn.
- **Anki:** mỗi Thẻ bản chất sinh 3–5 thẻ, ôn 10 phút/ngày.
- **Kata hàng tuần:** 30 phút viết lại một thuật toán đã học từ trí nhớ, không dùng AI.
- **Bảng ablation** cho mọi thay đổi trong project.

## Các mốc chốt

| Mốc | Tuần (ngày) | Tiêu chí |
|---|---|---|
| M1 Chốt đề tài flagship/đồ án | Tuần 12 (22–28/02/2027) | Proposal 1 trang, đã hỏi GVHD. **Kiểm tra hạn đăng ký đồ án của trường. Nếu sớm hơn thì kéo M1 lên tuần 8.** |
| M2 Flagship v0.5 | Tuần 18 (05–11/04/2027) | Detector trên dữ liệu tự gán nhãn, bảng ablation ≥4 dòng |
| M3 Flagship v1 | Tuần 25 (24–30/05/2027) | End-to-end detect → track → đếm → biển số trên video, có test |
| M4 Demo public | Tuần 32 (12–18/07/2027) | API FastAPI + demo Gradio trên HF Spaces |
| M5 Portfolio v1 + ứng tuyển đợt 1 | Tuần 33–34 (19/07–01/08/2027) | README chuẩn, Docker, blog, CV 1 trang; nộp 10–15 vị trí |
| M6 Ứng tuyển đợt 2 | Tuần 44–48 (10–11/2027) | Side project foundation model, luyện phỏng vấn + system design |

*Tùy chọn:* sau M2 (khoảng 04/2027) có thể nộp intern bán thời gian nếu không ảnh hưởng đồ án. Không nhận intern toàn thời gian trước khi bảo vệ.

---

## Giai đoạn 1: Nền móng (tuần 1–12; 07/12/2026 – 28/02/2027)

| Tuần | Chủ đề → bản chất | Code lồng ghép | Project | Nguồn | Phải trả lời được | Đầu ra |
|---|---|---|---|---|---|---|
| [ ] 1 (03–13/12, bắt đầu sớm) | Ảnh là ma trận: kênh, dtype, dải giá trị, BGR/RGB, tọa độ (x,y) vs (row,col) | NumPy indexing, broadcasting, tràn uint8; cv2.imread/imshow; Git, repo | Khởi tạo repo, CLAUDE.md, Thẻ bản chất, nhật ký | Szeliski ch.2 (2.3), 3.1; CS231n Python/NumPy tutorial; OpenCV "Core operations" | Vì sao 200+100 trên uint8 ra 44? Vì sao ảnh OpenCV hiện "xanh lè"? | Notebook 10 thí nghiệm "đoán → chạy"; 3 thẻ bản chất |
| [ ] 2 (14–20/12) | Xử lý điểm và lọc: histogram, CLAHE, HSV/LAB, threshold (global/Otsu/adaptive), convolution, Gaussian/median | **Tự cài conv2d** (padding, stride), so với cv2.filter2D; vectorize | Kata: tách biển trắng/vàng bằng HSV + threshold trên 20 ảnh tự chụp | Szeliski 3.1–3.3; OpenCV tutorials "Image Processing" | Otsu tối ưu đại lượng gì? Khi nào median thắng Gaussian? | conv2d khớp cv2 (sai số <1e-5); bảng so sánh 3 kiểu threshold |
| [ ] 3 (21–27/12) | Cạnh và hình thái học: Sobel, Canny (NMS 1D, hysteresis), erode/dilate/open/close, contours, connected components | cv2.findContours, đặc trưng contour (area, aspect ratio, minAreaRect) | Mini project 0a: đếm vật thể (xu/thuốc) + lọc ứng viên vùng biển số bằng contour | Szeliski 3.3, 7.2; OpenCV docs Contours | Canny dùng 2 ngưỡng để làm gì? Opening khác closing ra sao? | Đếm đúng ≥90% trên 30 ảnh tự chụp |
| [ ] 4 (28/12–03/01) | Hình học ảnh: affine, perspective, homography, nội suy khi resize, **letterbox**; video I/O, background subtraction (MOG2) | **Tự cài letterbox** + biến đổi ngược tọa độ bbox; warpPerspective; VideoCapture | **Mini project 0b: đếm xe bằng OpenCV thuần** (MOG2 + contour + vạch ảo). Baseline cổ điển để sau so với DL | Szeliski 2.1, 3.6, 8.1; OpenCV docs Geometric Transformations, Background Subtraction | Homography cần tối thiểu mấy cặp điểm, vì sao? Letterbox khác resize thẳng thế nào với detector? | Video demo đếm xe + bảng sai số so với đếm tay |
| [ ] 5 (04–10/01) | Học máy là tối ưu: kNN, linear classifier, **softmax + cross-entropy**, regularization, SGD | **Tự cài softmax/CE ổn định số**; gradient số vs giải tích | Phân loại crop xe (máy/ô tô) bằng linear classifier | CS231n L2–L3; EECS498 L2–L4; UDL ch.2, 5, 6; CS231n A1 Q1–Q2 | Vì sao trừ max không đổi softmax? CE liên hệ gì với MLE? | A1 Q1–Q2 xong; gradient check <1e-6 |
| [ ] 6 (11–17/01) | Backprop và đồ thị tính toán | **Tự viết lại micrograd "cold rebuild"** | MLP nhỏ trên dữ liệu đồ chơi | Karpathy L1 micrograd; CS231n L4; EECS498 L5–L6; UDL ch.7 | Vì sao gradient phải cộng dồn khi một node dùng nhiều lần? | micrograd pass test so với PyTorch autograd |
| [ ] 7 (18–24/01) | PyTorch train loop: Tensor, autograd, nn.Module, Dataset/DataLoader, split, overfit-one-batch | Train loop từ đầu (không Lightning); seed, device | Dataset class cho crop xe tự thu (≥300 crop) | CS231n A1 Q3, Q5; PyTorch tutorials; d2l ch.3–5 | Vì sao model.eval() và torch.no_grad()? Vì sao overfit 1 batch trước? | Train loop chạy, loss giảm, log CSV |
| [ ] 8 (25–31/01) | **CNN**: conv layer, receptive field, pooling, đếm tham số/FLOPs, LeNet/AlexNet | nn.Conv2d; tự tính shape; kiểm conv tự cài vs PyTorch | CNN nhỏ trên CIFAR-10 hoặc crop xe | CS231n L5; EECS498 L7; d2l ch.7; paper AlexNet (mục 3–4); CS231n A2 Q3 | Vì sao chia sẻ trọng số hiệu quả hơn FC trên ảnh? Receptive field tăng thế nào? | CIFAR-10 ≥70% |
| [ ] 9 (01–07/02) **Đệm Tết** | Ôn chủ động: viết lại conv, softmax/CE, backprop từ trí nhớ | Không học mới; Anki | — | Thẻ bản chất tuần 1–8 | Giải thích backprop cho người ngoài ngành trong 2 phút | 3–5 giờ; ≥40 thẻ Anki |
| [ ] 10 (08–14/02) | Training tricks: init, BatchNorm, dropout, Momentum/Adam, LR schedule, đọc loss curve | Hooks xem activation/gradient; LR finder | Ablation 4 dòng trên CNN tuần 8 | Karpathy L4; CS231n L3, L6; EECS498 L10–11; paper BatchNorm (mục 1–3); UDL ch.9; CS231n A2 Q1–Q2 | BN khác gì giữa train và eval? Vì sao dropout scale 1/(1-p)? | Bảng ablation (±BN, ±dropout, SGD vs Adam) |
| [ ] 11 (15–21/02) | Kiến trúc và transfer learning: VGG, **ResNet**; fine-tune vs feature extraction; normalize mean/std; augmentation có chủ đích | timm/torchvision; transforms v2 vs AlbumentationsX | **Mini project 1: phân loại phương tiện VN**, so 3 chiến lược fine-tune | CS231n L6; EECS498 L8; paper VGG (mục 2), ResNet (mục 3); d2l ch.8 | Vì sao residual giúp mạng sâu train được? Augmentation nào SAI với biển số? | ≥90% val + bảng ablation augmentation |
| [ ] 12 (22–28/02) **M1** | Đánh giá mô hình: confusion matrix, P/R/F1, PR curve, data leakage (frame liền kề!), error analysis | Tự viết metrics, so sklearn; split theo video/scene | README mini project 1; **chốt flagship, proposal 1 trang** | UDL ch.8; Made With ML "Evaluation"; CS231n notes | Vì sao split ngẫu nhiên theo frame là gian lận? Khi nào ưu tiên recall? | Proposal gửi GVHD; mini project 1 lên GitHub |

## Giai đoạn 2: Detection và dữ liệu (tuần 13–18; 01/03 – 11/04/2027)

| Tuần | Chủ đề → bản chất | Code lồng ghép | Project | Nguồn | Phải trả lời được | Đầu ra |
|---|---|---|---|---|---|---|
| [ ] 13 (01–07/03) | Nền detection: bbox format, **IoU**, **NMS**, anchor vs anchor-free, two-stage vs one-stage | **Tự cài IoU (vectorized), NMS**, so torchvision.ops.nms | Faster R-CNN pretrained trên video giao thông VN, ghi lỗi | CS231n L9; EECS498 L15; paper Faster R-CNN (3.1), YOLOv1 (mục 2) | Ngưỡng IoU của NMS cao/thấp gây lỗi gì khi xe máy dày đặc? | IoU/NMS khớp torchvision; 1 trang ghi chú paper |
| [ ] 14 (08–14/03) | **mAP** (@0.5, @0.5:0.95), FPN, DETR + Hungarian → vì sao YOLO26 bỏ được NMS | **Tự cài mAP**, so pycocotools/Ultralytics val | Bộ test cố định (tách theo video/scene) | Paper FPN (3), DETR (3.1), YOLO26 arXiv 2606.03748 (3.2.1); EECS498 A5 | mAP@0.5:0.95 phạt gì mà @0.5 bỏ qua? Gán one-to-one thay NMS thế nào? | mAP tự cài lệch <1% |
| [ ] 15 (15–21/03) | **Dữ liệu**: định nghĩa lớp, guideline gán nhãn, nhất quán nhãn, pre-label | Script trích frame (giãn cách, khử trùng), COCO ↔ YOLO | Quay ≥10 video (ngày/đêm/mưa); gán 400–600 frame (CVAT/Label Studio), pre-label bằng SAM 3/YOLO | Docs CVAT/Label Studio; SAM 3 (Ultralytics); UIT-VinaDeveS22 | "Xe máy chở hàng cồng kềnh" xếp lớp nào, vì sao phải ghi vào guideline? | Guideline 1 trang + dataset v0 có version |
| [ ] 16 (22–28/03) | Baseline YOLO: backbone/neck/head, loss, hyperparameter chính | Ultralytics train/val; W&B hoặc MLflow | **Baseline YOLO26n vs YOLO11n** trên dataset v0 (+ UIT-VinaDeveS22) | Ultralytics docs; paper YOLO26 mục 3 | Baseline "ngu" đến đâu là đủ? Vì sao so trên split cố định? | Bảng mAP50-95 theo lớp, ms/ảnh |
| [ ] 17 (29/03–04/04) | **Error analysis**: FP/FN theo vật nhỏ, che khuất, đêm, mưa, nhầm lớp | supervision để vẽ/lọc; xuất ảnh lỗi theo nhóm | Bảng lỗi ≥100 mẫu; gán thêm nhãn **có mục tiêu** | Ultralytics Metrics; Made With ML "Evaluation" (slices) | Nhóm lỗi lớn nhất là gì, vì sao tin nguyên nhân đó? | Biểu đồ Pareto lỗi; dataset v1 |
| [ ] 18 (05–11/04) **M2** | Cải tiến theo lỗi: imgsz cho vật nhỏ, mosaic/copy-paste, mất cân bằng lớp, so kiến trúc | Config YAML, ablation có hệ thống; RF-DETR (Apache-2.0) 1 lần | Flagship v0.5 | Paper RF-DETR arXiv 2511.09554; Ultralytics Augmentation | Cải tiến nào thật, cái nào do nhiễu seed? | Ablation ≥4 dòng (2 seed); README v0.5 |

## Giai đoạn 3: Flagship v1 và đồ án (tuần 19–29; 12/04 – 27/06/2027)

| Tuần | Chủ đề → bản chất | Code lồng ghép | Project | Nguồn | Phải trả lời được | Đầu ra |
|---|---|---|---|---|---|---|
| [ ] 19 (12–18/04) | Tracking: **Kalman** (predict/update), **Hungarian**, SORT | **Tự cài tracker IoU + Hungarian** + Kalman 1 chiều | Tracker tự viết trên output detector | Paper SORT (3); ByteTrack (3) | Vì sao ByteTrack giữ box score thấp? Kalman tin đo đạc hay dự đoán khi nào? | Tracker chạy video 1 phút |
| [ ] 20 (19–25/04) | ByteTrack/BoT-SORT; đếm qua vạch, chống đếm trùng; MOTA/IDF1 | Ultralytics track + supervision LineZone; ROI polygon | Đếm theo loại xe trên 3 video có ground truth | Ultralytics Track; supervision docs | ID switch ảnh hưởng số đếm thế nào? | Sai số đếm theo lớp <10% |
| [ ] 21 (26/04–02/05) **Đệm 30/4** | Ôn + viết chương "Cơ sở lý thuyết" đồ án | — | Báo cáo | Thẻ bản chất tuần 13–20 | Giải thích pipeline end-to-end trong 2 phút | 8–10 trang báo cáo |
| [ ] 22 (03–09/05) | **Biển số 1**: detect biển, nắn phẳng 4 góc, CLAHE, tách 2 dòng | YOLO pose/keypoint 4 góc → warpPerspective (dùng lại tuần 4) | Dataset biển số (Kaggle + tự chụp), plate detector | Kaggle "Vietnam License Plate Segment"; Szeliski 8.1 | Vì sao nắn phẳng giúp OCR hơn crop bbox? | mAP biển số; ảnh trước/sau rectify |
| [ ] 23 (10–16/05) | **OCR**: OCR pretrained vs CRNN+CTC; hậu xử lý theo cú pháp biển VN; voting theo track | Regex biển VN; vote ký tự qua nhiều frame | Plate OCR end-to-end | Paper CRNN (mục 2); PaddleOCR docs | CTC giải quyết gì mà softmax từng ký tự không làm được? | Exact-match + CER trên ≥100 biển |
| [ ] 24 (17–23/05) | Segmentation: semantic vs instance, **U-Net**, **Mask R-CNN**, SAM → SAM 3 | SAM 3 tạo mask ROI làn / auto-label | Gán nhãn nhanh 1 lớp mới bằng SAM 3, đo thời gian tiết kiệm | Paper U-Net (2), Mask R-CNN (3, RoIAlign), SAM 3 arXiv 2511.16719; CS231n L9 | RoIAlign sửa lỗi gì của RoIPool? | Bảng thời gian gán tay vs SAM |
| [ ] 25 (24–30/05) **M3** | Code chuẩn: package src/, config, logging, unit test | pytest (IoU/NMS/letterbox/OCR-grammar); pre-commit, ruff | Refactor → CLI `python -m app.run --video ...` | Made With ML (Organization, Testing, Styling) | Hàm nào bắt buộc phải có test, vì sao? | Flagship v1 chạy 1 lệnh; ≥15 test pass |
| [ ] 26 (31/05–06/06) **Đệm thi** | Thi cử | — | — | — | — | 2–3 giờ Anki |
| [ ] 27 (07–13/06) **Đệm đồ án** | Hoàn thiện báo cáo: thực nghiệm, ablation, hạn chế | Xuất bảng/biểu đồ tự động từ log | Báo cáo đầy đủ | — | Hạn chế lớn nhất và vì sao? | Bản nháp hoàn chỉnh |
| [ ] 28 (14–20/06) | Chuẩn bị bảo vệ: slide, video demo, câu phản biện | Chạy lại toàn bộ trên máy sạch | Video demo 2–3 phút | — | 20 câu phản biện tự soạn | Slide + video |
| [ ] 29 (21–27/06) **Đệm bảo vệ** | Bảo vệ đồ án (theo lịch trường) | — | — | — | — | Đồ án hoàn tất |

## Giai đoạn 4: Deploy và MLOps (tuần 30–37; 28/06 – 22/08/2027)

| Tuần | Chủ đề → bản chất | Code lồng ghép | Project | Nguồn | Phải trả lời được | Đầu ra |
|---|---|---|---|---|---|---|
| [ ] 30 (28/06–04/07) | **ONNX**: đồ thị tĩnh, opset, dynamic axes; NMS trong/ngoài graph | Export → ONNX Runtime; Netron; so output (atol) | Inference flagship bằng ORT CPU | Ultralytics Export; ONNX Runtime docs | Vì sao output ONNX lệch nhẹ PyTorch, lệch bao nhiêu là chấp nhận được? | Bảng sai số + latency |
| [ ] 31 (05–11/07) | **Quantization** FP16/INT8, calibration; TensorRT (Colab GPU), OpenVINO (CPU) | Benchmark chuẩn (warm-up, nhiều lần đo) | So 4 runtime | Docs TensorRT, OpenVINO, Ultralytics Export | INT8 mất accuracy ở đâu? Vì sao calibration data phải giống dữ liệu thật? | Bảng mAP và ms theo runtime |
| [ ] 32 (12–18/07) **M4** | Phục vụ mô hình: REST, sync/async, schema; demo UI | **FastAPI** (pydantic), **Gradio**; HF Spaces | API `/predict`, `/count` | FastAPI, Gradio docs; Made With ML "RESTful API" | Vì sao load model 1 lần lúc startup? | Link demo public |
| [ ] 33 (19–25/07) **M5** | **Docker** (multi-stage, CPU image), README chuẩn, blog | Dockerfile, compose, Makefile | README (vấn đề → dữ liệu → baseline → lỗi → cải tiến → deploy), blog Viblo/Medium | Made With ML (Docker, Documentation) | Image nặng vì đâu, cắt thế nào? | `docker run` chạy; blog #1; CV 1 trang |
| [ ] 34 (26/07–01/08) | Profiling pipeline video: decode → preprocess → infer → postprocess → track; RTSP/FFmpeg | cProfile; thread đọc frame; batch | Tối ưu nút thắt lớn nhất; **nộp đơn đợt 1** | OpenCV VideoCapture; Ultralytics Streaming | Nút thắt ở CPU hay GPU, chứng minh bằng số nào? | FPS trước/sau; 10–15 đơn |
| [ ] 35 (02–08/08) | Testing và CI; version dữ liệu/mô hình | GitHub Actions (lint + pytest); **DVC**; model card | CI xanh | Made With ML (CI/CD, Versioning); DVC docs | Vì sao dữ liệu cũng cần version? | Badge CI; `dvc pull` tái tạo dataset |
| [ ] 36 (09–15/08) | Data-centric vòng 2: drift (ngày→đêm, mưa), active learning thủ công | Chọn frame confidence thấp để gán nhãn | Flagship v1.1 thêm dữ liệu đêm/mưa | Made With ML "Monitoring" | Mẫu nào lợi nhất cho mỗi giờ gán nhãn? | mAP theo điều kiện trước/sau |
| [ ] 37 (16–22/08) | Ôn tổng hợp + phỏng vấn thử lần 1 | Kata IoU/NMS/letterbox 30 phút | Blog #2 ("Vì sao YOLO26 bỏ NMS") | Ghi chú tuần 13–36 | Trình bày flagship 5 phút + 10 câu đào sâu | Biên bản mock + danh sách lỗ hổng |

## Giai đoạn 5: Transformer, foundation models, project phụ (tuần 38–43; 23/08 – 03/10/2027)

| Tuần | Chủ đề → bản chất | Code lồng ghép | Project | Nguồn | Phải trả lời được | Đầu ra |
|---|---|---|---|---|---|---|
| [ ] 38 (23–29/08) | Attention/Transformer → **ViT** (patch/position embedding, CLS) | **Tự cài self-attention + patch embedding** | Fine-tune ViT nhỏ cho mini project 1, so ResNet | CS231n L8; EECS498 L13; UDL ch.12; paper ViT (3); CS231n A3 Q1 | Vì sao ViT cần nhiều dữ liệu hơn CNN? | So sánh acc, tham số, ms |
| [ ] 39 (30/08–05/09) **Lễ 2/9** | Self-supervised, **CLIP**, **DINOv2/v3** | CLIP zero-shot qua HF transformers | Zero-shot phân loại phương tiện vs fine-tune | CS231n L12, L16; paper CLIP (2.3), DINOv3 arXiv 2508.10104; CS231n A3 Q2, Q4 | Contrastive loss kéo/đẩy gì? Vì sao zero-shot kém với biển số? | Bảng zero-shot vs fine-tune |
| [ ] 40 (06–12/09) | **Project phụ: anomaly detection** bằng patch feature DINOv2/v3 + memory bank kNN (ý tưởng PatchCore) | Feature map, kNN (faiss/torch.cdist), AUROC | MVTec AD (3–5 lớp) | Paper PatchCore (3); MVTec AD | Vì sao chỉ train ảnh "tốt" vẫn phát hiện được lỗi? | Image/pixel-AUROC trên 3 lớp |
| [ ] 41 (13–19/09) | Ablation project phụ; open-vocabulary (YOLOE-26 / SAM 3 text) | Gradio demo heatmap lỗi | Project phụ hoàn chỉnh + demo | Ultralytics YOLOE/SAM 3 docs | Đánh đổi kích thước memory bank vs tốc độ? | Repo phụ có README + demo |
| [ ] 42 (20–26/09) | Đọc paper sâu: DETR, RF-DETR, YOLO26; đọc 3 lượt | Tái hiện 1 bảng nhỏ (latency YOLO26 có/không NMS trên CPU) | Blog #3 | Các paper đã nêu | Tóm tắt mỗi paper 5 câu: vấn đề, ý tưởng, bằng chứng, hạn chế, áp dụng | 3 bản tóm tắt |
| [ ] 43 (27/09–03/10) | VLM ở mức hiểu biết; **đệm** | Gọi 1 VLM mở mô tả cảnh giao thông | Mục "VLM vs pipeline chuyên dụng" trong README | CS231n L16 | Khi nào KHÔNG nên dùng VLM để đếm xe? | Phân tích 1 trang |

## Giai đoạn 6: Ứng tuyển đợt 2 và phỏng vấn (tuần 44–48; 04/10 – 07/11/2027)

| Tuần | Chủ đề | Việc chính | Đầu ra |
|---|---|---|---|
| [ ] 44 (04–10/10) | Hồ sơ: CV 1 trang, GitHub profile, LinkedIn; bullet có số liệu | Ghim 2 repo, GIF demo; đối chiếu JD AI+DI, DXTech, FPT Telecom | CV v2; 15–20 đơn đợt 2 |
| [ ] 45 (11–17/10) | Ôn ~100 câu lý thuyết (CNN, BN, loss, IoU/NMS/mAP, tracking, ONNX/INT8, ViT/CLIP) | Anki + Claude đóng vai người phỏng vấn (chỉ hỏi) | ≥85% trả lời đạt trên 20 câu ngẫu nhiên |
| [ ] 46 (18–24/10) | **System design CV**: đếm xe cho 50 camera RTSP (edge/server, batching, decode, lưu trữ, giám sát, chi phí) | Vẽ sơ đồ, ước tính FPS/GPU; mục "Scaling" trong README | 2 bản thiết kế 1 trang |
| [ ] 47 (25–31/10) | Live coding + mock interview | IoU/NMS/conv/letterbox trong 30 phút; array/hash cơ bản | 2 buổi mock |
| [ ] 48 (01–07/11) | Tổng kết | Retrospective: sai ở đâu, làm khác gì | Kế hoạch 3 tháng tiếp |

---

## Khi bị trễ tiến độ
Cắt theo thứ tự tuần 42 → 43 → 41 (project phụ thu gọn còn notebook + README). **Không cắt** tuần 2–4, 12, 17 (error analysis) và 33 (README/Docker).

## Nguồn học chính

| Nguồn | Dùng tuần | Link |
|---|---|---|
| Stanford CS231n Spring 2025 (L1–L18, A1–A3) | 5–14, 24, 38–39 | https://cs231n.stanford.edu/2025/schedule.html · https://cs231n.github.io/ |
| Michigan EECS 498-007 FA2019 (22 video) | 5–14, 38 | https://web.eecs.umich.edu/~justincj/teaching/eecs498/FA2019/schedule.html |
| Karpathy – Neural Networks: Zero to Hero | 6, 10 | https://karpathy.ai/zero-to-hero.html |
| fast.ai Practical Deep Learning (nguồn phụ) | 11, 32 | https://course.fast.ai/ |
| Dive into Deep Learning (đọc bản tiếng Anh là chính) | 7–11 | https://d2l.ai · https://vi.d2l.ai/ |
| Prince – Understanding Deep Learning | 5–10, 12, 38 | https://udlbook.github.io/udlbook/ |
| Szeliski – Computer Vision: A&A 2nd ed | 1–4, 22 | https://szeliski.org/Book/ |
| Goodfellow – Deep Learning (tra cứu) | — | https://www.deeplearningbook.org/ |
| Machine Learning cơ bản – Vũ Hữu Tiệp | 5–7 | https://machinelearningcoban.com |
| Made With ML (MLOps) | 12, 17, 25, 32–36, 46 | https://madewithml.com/ |
| OpenCV docs | 1–4, 22, 34 | https://docs.opencv.org/ |
| Ultralytics docs | 16–24, 30–31, 41 | https://docs.ultralytics.com/ |

**Paper theo tuần:** AlexNet 3–4 (t8) · BatchNorm 1–3 (t10) · VGG 2, ResNet 3 (t11) · Faster R-CNN 3.1, YOLOv1 2 (t13) · FPN 3, DETR 3.1, YOLO26 3.2.1 (t14) · RF-DETR (t18) · SORT, ByteTrack 3 (t19) · CRNN (t23) · U-Net 2, Mask R-CNN 3, SAM 3 (t24) · ViT 3 (t38) · CLIP 2.3, DINOv3 (t39) · PatchCore 3 (t40).

## Dataset

| Dataset | Dùng cho | License/ghi chú |
|---|---|---|
| Video tự quay (cầu vượt, bãi xe) | Flagship (chính) | Của mình; làm mờ biển số khi public |
| UIT-VinaDeveS22 (1.364 ảnh) | Detection xe VN | Học thuật; tải theo hướng dẫn nhóm tác giả |
| Kaggle "Vietnam License Plate Segment" (~5.000 ảnh, 1 và 2 dòng) | Biển số | Kiểm tra license trên Kaggle |
| Kaggle "VNLicensePlate_yolov7" (1.000 ảnh) | Detect biển | Kaggle |
| VinText | OCR tiếng Việt (mở rộng) | Chỉ nghiên cứu/giáo dục, không phân phối lại |
| MVTec AD / VisA | Project phụ anomaly | CC BY-NC-SA 4.0 / CC BY 4.0 |

## Ghi chú công cụ và license (kiểm tra lại khi cài)
- PyTorch phát hành khoảng 2 tháng/lần trong 2026 (bản 2.15 ra 28/10/2026). Cài theo lệnh trên pytorch.org, đừng copy lệnh cũ.
- OpenCV 5.x đã ra; API Python cv2 gần như không đổi. Học cv2 là đủ.
- Ultralytics YOLO26 (01/2026): bỏ được NMS nhờ gán one-to-one. Vẫn phải tự cài NMS để hiểu vì sao.
- **License:** Ultralytics và AlbumentationsX là AGPL-3.0 → repo flagship để license AGPL-3.0 công khai. Phương án Apache-2.0: RF-DETR. Hiểu chuyện license là điểm cộng khi phỏng vấn.
- Lịch trường (hạn đăng ký đồ án, thi, bảo vệ) chỉ là giả định. Đối chiếu thông báo khoa rồi dời M1 và các tuần đệm.
