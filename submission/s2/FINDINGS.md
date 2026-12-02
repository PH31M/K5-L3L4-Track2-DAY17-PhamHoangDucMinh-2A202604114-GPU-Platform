# S2 · Findings

<!-- KHUNG TRỐNG: chỉ có đề mục và câu hỏi gợi ý. Nội dung, số liệu và giải thích do bạn tự viết.
     Xóa các dòng chú thích này khi điền xong. Mỗi con số phải ghi nguồn (file JSON) và đơn vị. -->

## 1. Dự đoán so với số đo (CP3)

Nguồn: `submission/s2/predictions.yaml` (commit `efd8aa4`) và `results/s2/matrix.json`.

<!-- Bảng 3 workload × 3 chế độ: dự đoán → đo (speed-up so với sequential, n = 8).
     Với mỗi ô lệch đáng kể: tại sao bạn đoán như vậy, và điều gì thực tế khác? (GIL, spawn, pool startup, IO chờ...) -->

## 2. Sửa lỗi spawn và async

<!-- Lần đầu chạy matrix, ô nào lỗi và lỗi gì? Vì sao (pickle, import lại module khi spawn)? Bạn đã sửa gì ở
     lab/s2/demo_spawn.py và lab/s2/executors.py, và vì sao sửa như vậy? -->

## 3. Scaling W1 và Amdahl

Nguồn: `results/s2/scale_w1_processes.json` (thời gian của 1, 2, 4, 8 process).

<!-- Bảng: n, thời gian, speed-up S(n) = T(1)/T(n), hiệu suất S(n)/n.
     Fit hệ số s trong mô hình T(n)/T(1) = s + (1 - s)/n. Ghi cách fit.
     s phản ánh phần nào của chương trình? Tăng từ 4 lên 8 process có đáng không? -->

## 4. Chia kiện (CP4)

Nguồn: `results/s2/shard.json`.

<!-- Starter có hai lỗi: là gì? Bạn sửa ra sao ở lab/s2/shard.py? Kết quả: bao nhiêu kiện đúng một lần,
     imbalance bao nhiêu (ngưỡng 1,25)? -->

## 5. So sánh autoscale theo CPU và theo hàng đợi (CP4)

Nguồn: `results/s2/autoscale_cpu_sim.json` và `results/s2/autoscale_queue_sim.json`.

<!-- Bảng: p95 wait, worker-seconds, chi phí theo công thức lab, cho cả hai policy trên cùng trace.
     Vì sao CPU không phản ánh hàng đợi IO? Policy_queue của bạn dùng tín hiệu nào, và đánh đổi gì
     (worker-giây thêm vs thời gian chờ giảm)? Cold start ảnh hưởng thế nào? -->
