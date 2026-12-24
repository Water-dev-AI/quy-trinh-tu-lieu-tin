# Tìm tư liệu cho bản tin

Quy trình tiếng Việt giúp người dựng ghép từng đoạn lời dẫn với video, ảnh và nguồn kiểm chứng. Mỗi cảnh có ghi chú về **chi phí** và **quyền phát lại**.

## Dùng ngay

1. Mở [bản dùng trong chat mới](BAT%20DAU%20CHAT%20MOI%20-%20TU%20LIEU%20TIN.md), tải tệp hoặc sao chép toàn bộ nội dung vào chat riêng với trợ lý có khả năng tìm trên web.
2. Gửi kịch bản và, nếu có, danh mục nguồn của bạn. Chỉ chia sẻ với người có quyền xem. Giữ tài liệu cá nhân ngoài GitHub.
3. Gửi yêu cầu sau.

> Làm KB này. Tìm video theo từng đoạn, tra kho tôi gửi và tìm trên X cho mọi tin. Đánh dấu cảnh cần mua, chưa rõ phí hoặc chưa xác nhận quyền. Đề xuất cảnh miễn phí thay thế khi có.

Nếu mở cả thư mục trong Codex hoặc Claude Code, dùng [quy trình chính](PROMPT_PHAN_TICH_KICH_BAN.md). Hai cách dùng có cùng quy tắc. Không cần cài ứng dụng, khóa API hoặc GitHub Actions để đọc và dùng bộ tài liệu này. Một số nền tảng có thể yêu cầu đăng nhập riêng.

## Đọc kết quả

Ví dụ dưới đây minh họa cách ghi chú khi cùng một kho có nhiều loại tư liệu.

| Cảnh | Chi phí | Quyết định dựng |
|---|---|---|
| Họp báo do cơ quan tự quay | MIỄN PHÍ | Dùng khi điều khoản cho phép phát lại và đã ghi công đúng yêu cầu. |
| Cảnh quay trên cao cần thuê bao | CÓ PHÍ | Nếu chưa có giấy phép phù hợp, giữ để tham khảo và tìm cảnh thay thế. |
| Video nhân chứng chia sẻ lại | CHƯA RÕ PHÍ | Xác minh người quay, thời gian, địa điểm và quyền phát lại trước khi dùng. |

Bản phân tích thực tế cần link gốc, ngày kiểm tra và căn cứ cho từng cảnh. Cảnh hậu quả không chứng minh được khoảnh khắc sự việc xảy ra. Loại tư liệu từ báo lớn và hãng tin, kể cả bản đăng lại.

## Kiểm tra thêm

Có thể chạy [công cụ kiểm tra cục bộ](kiem_tra_ban_tin.py) với Python 3 khi có kịch bản TXT và bản phân tích Markdown.

```sh
python3 kiem_tra_ban_tin.py "Kịch bản gốc.txt" "Phân tích.md"
```

Công cụ đối chiếu nguyên văn, thứ tự đoạn, từ khóa và một số tên miền bị loại. Người dựng vẫn cần rà hình, phí, giấy phép và nội dung liên kết.

[Xem hướng dẫn bảo trì](HANDOFF.md)
