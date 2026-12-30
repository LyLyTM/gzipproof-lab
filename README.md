# gzipproof-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần)
các con số trong abstract [arXiv:2612.44904](https://arxiv.org/abs/2612.44904)
— *Directing an AI Agent to Verify Deployed C: A Case Study on GNU Gzip
in Isabelle/HOL* (Tjark Weber; nộp 28/12/2026). Chỉ đọc abstract; không
tái lập chứng minh Isabelle/HOL gốc.

## Abstract công bố gì

- **Việc đã làm**: một AI coding agent viết toàn bộ chứng minh, đặc tả
  hình thức và phát biểu định lý (hai phần sau được tinh chỉnh qua đối
  thoại với con người) cho compressor và decompressor của **GNU Gzip
  1.15**, không gồm phần xử lý file. Mã C từ đầu thập niên 1990, theo
  nguồn Gzip trừ chỗ công cụ chứng minh đòi thay đổi.
- **Kết quả chứng minh** (Isabelle/HOL + AutoCorres2): nén ở mọi mức đều
  giải nén về đúng đầu vào; decompressor trên đầu vào hợp lệ lẫn không
  hợp lệ đều dừng, không undefined behaviour, và thành công đúng khi đầu
  vào hợp lệ theo đặc tả hình thức của RFC 1951 và RFC 1952.
- **Quy mô**: development **72.444 dòng**, đúng cho **5 kiến trúc**, làm
  trong **6 tuần** với **416 tin nhắn ngắn** của con người. Trong **171
  giờ agent hoạt động**, model sinh văn bản **35 giờ**, khoảng **122 giờ**
  agent chờ kiểm chứng chứng minh. Agent cũng tìm thấy dead code và
  undefined behaviour trong Gzip, cùng lỗi trong công cụ chứng minh.

Abstract không nêu: số dòng C được chứng minh hay mức thay đổi so với
nguồn gốc, tên 5 kiến trúc, số mức nén, số từ/giờ của con người, chi phí
token/tính toán, số lượng dead code/undefined behaviour/lỗi công cụ,
hay kết quả lặp lại với model/người điều khiển khác.

## Phát hiện kiểm chứng (Fraction chính xác)

1. **Nút thắt là kiểm chứng chứng minh, không phải tốc độ model.** Chờ
   kiểm chứng chiếm 122/171 ≈ 71,35% giờ agent, gấp 122/35 ≈ 3,49 lần
   giờ model sinh văn bản (35/171 ≈ 20,47%). Theo Amdahl: model nhanh vô
   hạn cũng chỉ tăng tốc tối đa 171/136 ≈ 1,26 lần, trong khi loại bỏ
   chờ kiểm chứng cho trần 171/49 ≈ 3,49 lần. Giảm một nửa thời gian
   chờ tiết kiệm 61/171 ≈ 35,67% tổng giờ — hơn gấp ba mức tiết kiệm
   khi giảm một nửa thời gian sinh model (35/342 ≈ 10,23%). Muốn quy
   trình này nhanh hơn, đầu tư vào kiểm chứng tăng dần/song song đáng
   giá hơn model nhanh hơn.
2. **14 giờ agent không được giải thích.** 171 − 35 − 122 = 14 giờ
   (14/171 ≈ 8,19%) không thuộc hai thành phần abstract nêu. Chữ "about"
   chỉ gắn với 122: nếu đó là làm tròn tới giờ gần nhất, phần còn lại
   nằm trong [13,5; 14,5] giờ. Abstract không nói phần này là chạy công
   cụ khác, biên dịch C, hay chờ con người.
3. **Đòn bẩy 416 tin nhắn lớn nhưng mẫu số người chưa đo.** 72.444/416 =
   18.111/104 ≈ 174,14 dòng chứng minh mỗi tin nhắn; 171 giờ agent là
   ≈ 24,66 phút agent mỗi tin nhắn, nhưng chỉ ≈ 5,05 phút sinh model.
   Nhịp điều khiển: 208/3 ≈ 69,33 tin nhắn/tuần, ≈ 9,90 tin nhắn/ngày
   lịch. Tuy vậy abstract không nêu số từ hay giờ con người bỏ ra đọc
   đặc tả/định lý — phần việc phán đoán của con người không có mẫu số,
   nên "416 tin nhắn" chưa quy ra được chi phí người.
4. **Agent chỉ hoạt động khoảng 1/6 thời gian lịch.** 171 giờ trên
   6 × 7 × 24 = 1.008 giờ lịch là đúng 19/112 ≈ 16,96%; trung bình
   57/2 = 28,5 giờ agent/tuần, ≈ 4,07 giờ/ngày lịch. Năng suất:
   12.074 dòng/tuần, 24.148/57 ≈ 423,65 dòng/giờ agent và
   ≈ 2.069,83 dòng/giờ sinh model. Sáu tuần là thời gian lịch của dự
   án, không phải sáu tuần tính toán liên tục.
5. **Chia cho 5 kiến trúc là cách đọc sai.** 72.444/5 = 14.488,8 dòng
   mỗi kiến trúc không phải chi phí biên: một development dùng chung
   chứng minh cho cả năm kiến trúc, và abstract không nêu chi phí thêm
   kiến trúc thứ sáu. Tương tự, kết quả là **một** dự án, một người điều
   khiển có kinh nghiệm chứng minh định lý tương tác (theo phần mô tả
   quy trình), một toolchain — không có phương sai giữa các lần chạy để
   suy ra năng suất kỳ vọng cho dự án khác.
6. **Đối tượng đã chứng minh không nguyên vẹn là bản triển khai.** Phần
   xử lý file bị loại trừ, mã C bị thay đổi ở chỗ công cụ đòi hỏi (mức
   thay đổi không định lượng trong abstract), và tính đúng đắn là theo
   đặc tả RFC 1951/1952 do chính agent viết rồi con người tinh chỉnh.
   Chứng minh máy kiểm được loại bỏ lỗi chứng minh, nhưng lỗi đặc tả —
   đặc tả nói sai điều cần biết — vẫn là phán đoán của con người; đó là
   phần 416 tin nhắn phải gánh và abstract không đo được nó.

## Chạy

```bash
python3 -m unittest discover -s tests -v   # 15 test
python3 -m benchmarks.census               # bảng kiểm chứng
```

## English summary

Exact-arithmetic audit of arXiv:2612.44904 (an AI agent formally
verifying GNU Gzip 1.15 in Isabelle/HOL): 72,444 lines, 5 architectures,
6 weeks, 416 human messages, 171 agent-active hours split 35 generating
(35/171 ≈ 20.47%) vs about 122 waiting for proof checking (122/171 ≈
71.35%), leaving 14 unexplained hours (8.19%). Amdahl ceilings: an
infinitely fast model speeds the workflow by at most 171/136 ≈ 1.26x,
eliminating proof-check waiting by 171/49 ≈ 3.49x. Leverage is
18,111/104 ≈ 174.14 proof lines per human message, while agent activity
covers only 19/112 ≈ 16.96% of the six calendar weeks.
