# Đối chiếu MULTIRE-BENCH với bản thảo tiếng Việt

Đối tượng đối chiếu là Paper1_MULTIRE-BENCH_Unified_Benchmark_VN_final.docx, mục 3.1–3.3 và 4, cùng dữ liệu Git 33e1517. Các tệp bổ sung không thay đổi 20 JSON gốc. Kết luận là số lượng khớp, hợp đồng sáu thực thể mới được đáp ứng một phần.

## Đề nghị sửa Bảng 2 và mục 3.2

| Miền | Yêu cầu / hệ thống | Vai trò theo bài → JSON | Mơ hồ theo bài | regulatory trong JSON |
|---|---:|---:|---:|---|
| Healthcare | 39,2 | 5,8 → 8 | 4,2 | 5/5 true |
| Finance | 43,2 | 4,6 → 8 | 3,1 | 5/5 true |
| Safety-Critical IoT | 40,6 | 6,4 → 8 | N/A | 5/5 true |
| Enterprise | 41,4 | 7,2 → 8 | 3,8 | 5/5 false |
| Chung | 41,1 | 6,0 → 8 | 3,7 trên 15 hệ thống | 15/20 true |

Đếm hợp các chuỗi stakeholders phân biệt trong từng hệ thống cho kết quả 8 ở cả 20 tệp, trùng stakeholder_count. Đề xuất đổi tên cột thành “Số vai trò phân biệt trung bình mỗi hệ thống” và sửa chú thích về tên trường. Nếu đếm cá nhân hoặc vai trò chính, tác giả cần cung cấp bảng gốc và quy tắc đếm.

Điểm trong bài khớp khi nhân ambiguity_score cấp hệ thống với 5 và loại IoT theo chú thích. IoT vẫn có điểm 0,36 trong JSON. N/A chỉ áp dụng cho báo cáo thiếu chú thích. Không suy ra mức độ nghiêm ngặt hoặc tuân thủ một phần từ biến Boolean. Nếu giữ các mức này cần thêm nguồn.

## Sáu thực thể tại mục 3.1

| Thực thể | Kết quả và phần còn thiếu |
|---|---|
| Input | Đủ 20 văn bản tiếng Anh có mã REQ. Chưa có tài liệu gốc chứng minh nguồn thực tế, quyền sử dụng, hoặc bản ghi phỏng vấn. |
| Oracle | Đủ 822 ID trong phạm vi hệ thống. Manifest để null cho phân loại FR/NFR, ràng buộc riêng, phân xử và xác nhận chuyên gia. Dependencies không thay thế constraints. |
| Provenance | 362 mục lưu dưới khóa rút gọn, 199 khóa không duy nhất khi nối với mô tả. Bổ sung 822 vị trí theo ID và 362 liên kết suy ra theo quy tắc trong README. Cần xác nhận cách đánh số đoạn và nhãn thiếu bằng chứng. |
| Splits | Bổ sung 4 cách chia công khai theo miền cho nghiên cứu mới. Không có bằng chứng về tập kiểm thử ẩn hoặc phân chia lịch sử. |
| Context | Tổng hợp vai trò, ngôn ngữ, miền, điểm mơ hồ và cờ pháp lý. Thiếu kiến trúc và độ phức tạp. |
| Run record | Bổ sung mẫu trống. Để tái lập B1–B4 cần nhật ký thật, prompt, phiên bản mô hình, đầu ra và mã chấm điểm. |

## Đoạn đề xuất thay cho mô tả dữ liệu công bố

Phiên bản công bố gồm 20 tài liệu yêu cầu tiếng Anh thuộc bốn miền, với 822 yêu cầu tham chiếu, 362 mục ánh xạ mô tả–đoạn và 337 chú thích mơ hồ. Mỗi hệ thống có 8 vai trò phân biệt. Văn bản đầu vào đã phân đoạn và đánh mã yêu cầu. Sau khi bỏ tiền tố mã, 485 phát biểu trùng nguyên văn với mô tả tham chiếu. Toàn bộ 337 phát biểu còn lại có chú thích mơ hồ. Thiết kế này cho phép đánh giá chuẩn hóa và định vị bằng chứng, nhưng hạn chế khả năng suy rộng sang khơi gợi yêu cầu từ hội thoại chưa phân đoạn.

Ở mục 4.2, cần giới hạn diễn giải điểm truy vết tuyệt đối trong phạm vi phép đo đã dùng. Vị trí nguồn đúng chưa chứng minh mọi chi tiết đều có căn cứ. Nên bổ sung đối chứng sao chép đầu vào và định nghĩa mẫu số. Mục 3.1 và 4.2 cùng dùng số Bảng 4, cần đánh lại số và tham chiếu chéo.
