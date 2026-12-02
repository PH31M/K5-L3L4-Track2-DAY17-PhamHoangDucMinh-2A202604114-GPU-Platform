# Báo cáo cá nhân · Lab 17

## 1. Thông tin học viên

- Họ và tên: Phạm Hoàng Đức Minh
- MSSV: 2A202604114
- Ngày học Day17: 01/12/2026
- [Repo của Phạm Hoàng Đức Minh](https://github.com/PH31M/K5-L3L4-Track2-DAY17-PhamHoangDucMinh-2A202604114-GPU-Platform)

## 2. Tóm tắt cách làm

Đợt chạy cục bộ dùng macOS arm64, Python 3.11.18 và MSSV `2A202604114`. Kiểm tra môi trường xác nhận Python, `spawn` và máy chủ IO cục bộ đều hoạt động. Sau đó, các lệnh của lab đo scaling W1, kiểm tra chia kiện và chạy hai mô phỏng autoscale trên cùng trace. [Kiểm tra môi trường](../../results/2A202604114-local/local.json) · [Kết quả S2](../../results/2A202604114-local/s2.json)

## 3. Kết quả và bằng chứng

### S1 — GPU

- Mốc ban đầu: [benchmark `baseline`](../../results/s1/bench_baseline.json) và [profile summary](../../results/s1/profile_baseline_summary.json). Trung vị mỗi bước train là 6,11 ms chờ batch và 16,72 ms chuyển dữ liệu cộng tính toán.
- Ba lượt thử: [`workers1`](../../results/s1/bench_workers1.json), [`infer_batch32`](../../results/s1/bench_infer_batch32.json) và [`infer_batch64`](../../results/s1/bench_infer_batch64.json). Cả ba lượt hợp lệ trên GPU và đạt agreement 100%. [STACK.md](../../submission/s1/STACK.md) · [OPTIMISE.md](../../submission/s1/OPTIMISE.md)
- Tag xuất: `infer_batch64`, đạt 2.750,73 ảnh/s, p95 4,54 ms mỗi batch và cold start 0,198 s. [s1.json](../../results/s1.json)

### S2 — Cụm worker

**Scaling W1.** Lấy thời gian của một process làm mốc. [Kết quả scaling](../../results/2A202604114-local/s2/scale_w1_processes.json)

| Số process | Thời gian (giây) | Speed-up |
|---:|---:|---:|
| 1 | 1,090 | 1,00× |
| 2 | 0,619 | 1,76× |
| 4 | 0,375 | 2,91× |
| 8 | 0,294 | 3,70× |

**Chia kiện.** Bốn worker xử lý đúng một lần cả **6.000 kiện**, với độ lệch tải **1,03×**. [Kết quả shard](../../results/2A202604114-local/s2/shard.json)

**Autoscale.** Cả hai policy dùng seed **1500** sinh từ MSSV và phục vụ **1.896 yêu cầu**. [Mô phỏng CPU](../../results/2A202604114-local/s2/autoscale_cpu_sim.json) · [Mô phỏng hàng đợi](../../results/2A202604114-local/s2/autoscale_queue_sim.json)

| Chỉ số | Theo CPU | Theo hàng đợi |
|---|---:|---:|
| p95 thời gian chờ | 155 giây | 15 giây |
| Worker-giây | 239 | 840 |
| Chi phí theo công thức lab | 29.652 | 3.439,6 |

Matrix S2 đang chờ bộ dự đoán cá nhân được commit trước khi đo. Dự đoán và matrix hiện có trong repo là tài liệu tham khảo. [Hướng dẫn CP3](../../CHECKPOINTS.md#cp3--dự-đoán-và-đo-các-cách-chạy-song-song)

### S3 — Thiết kế scale

Thiết kế cá nhân chưa hoàn thành. LogiX-VN, ví dụ phân loại kiện hàng cho 100 trạm kho, là thiết kế tham khảo từ repo Nguyễn Cao Minh. [Thiết kế tham khảo](../../submission/s3/DESIGN.md)

`python run.py s3 check` đạt **19/19** trên thiết kế tham khảo. Checker xác nhận sizing, các manifest, readiness probe và sự nhất quán với hai tệp kết quả mà thiết kế dẫn chiếu. [Cấu hình thiết kế](../../submission/s3/design.yaml) · [Số liệu S1 tham khảo](../../results/s1.json) · [Số liệu S2 tham khảo](../../results/s2.json)

## 4. Quyết định kỹ thuật

So sánh hai policy trên cùng seed và cùng cold start để đo ảnh hưởng của tín hiệu scale. Với trace này, policy hàng đợi dùng thêm **601 worker-giây**, giảm p95 chờ **140 giây** và giảm chi phí mô phỏng khoảng **88,4%**. [Kết quả S2](../../results/2A202604114-local/s2.json)

## 5. Khó khăn và cách xử lý

Máy Mac chạy được benchmark cục bộ. Phần đo S1 cần phiên GPU để xác nhận throughput, latency và cold start. Trong khi chờ GPU, fixture của đề cung cấp đầu vào cho mô phỏng S2. [Hướng dẫn sử dụng fixture](../../docs/setup.md#4-chuyển-bằng-chứng-giữa-hai-môi-trường)

## 6. Tự đánh giá

Đã có kết quả kiểm tra laptop, scaling W1, shard và hai mô phỏng autoscale mới. Phần còn thiếu gồm số đo S1 trên GPU, dự đoán và matrix CP3, cùng thiết kế cá nhân CP5.

Codex hỗ trợ chạy các lệnh kiểm tra, tổng hợp JSON sinh từ lệnh và cập nhật báo cáo. Đợt chạy cục bộ dùng code hiện có trong repo, được đối chiếu từ repo tham khảo.

## 7. Tài liệu tham khảo
