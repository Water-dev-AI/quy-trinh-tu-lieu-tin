# Bàn giao và bảo trì

## Phạm vi

Đây là bộ tài liệu độc lập, không có máy chủ, cơ sở dữ liệu hay bước triển khai. Đầu vào là kịch bản và kho nguồn tùy chọn. Đầu ra là phân tích từng đoạn kèm link tư liệu, mức xác minh, phí và quyền sử dụng.

## Cấu trúc

README.md hướng dẫn người dựng. AGENTS.md và CLAUDE.md chỉ trợ lý tới prompt chính. Bản cho chat mới gồm lời mở đầu và nguyên văn prompt chính. Công cụ Python chỉ đọc hai tệp cục bộ khi người dùng chủ động chạy.

## Tiến độ

Đã tích hợp tra cứu kho tùy chọn, tìm trên X cho mọi tin, Douyin theo tuần, Bilibili bằng chữ giản thể, kiểm tra nguồn chính chủ, tách phí khỏi quyền và rà sáu tiêu chí trước khi bàn giao.

## Lần cập nhật tiếp theo

1. Đọc yêu cầu mới, chỉ sửa phần liên quan. Nếu nhiều người cùng sửa, dùng nhánh riêng, tránh ghi đè thay đổi của người khác.
2. Cập nhật prompt chính và đồng bộ bản chat. Thử lại tình huống một kênh có cả clip miễn phí, thuê bao và chưa rõ điều khoản. Kiểm tra cả tình huống không có kho.
3. Rà từng tệp trước khi đăng. Không đưa kịch bản thật, danh mục riêng, tệp phiên, mật khẩu hay khóa truy cập vào kho hoặc lịch sử thay đổi.
4. Giữ GitHub Actions tắt. Kiểm tra tại máy, ghi thay đổi với tiền tố `[quy-trinh-tu-lieu-tin]` và cập nhật mục tiến độ khi có thay đổi quan trọng.
