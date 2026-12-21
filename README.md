# Roblox Radar cho Ngao & Beo

Cài Python 3.11+ với lệnh python trong PATH. Trong PowerShell tại thư mục mã nguồn, đặt $env:YOUTUBE_API_KEY = "YOUR_KEY" bằng khóa YouTube Data API v3 của bạn rồi chạy python radar.py để tạo báo cáo đầu tiên. Chỉ dùng thư viện chuẩn. Lịch sử và kho lời kể nội bộ không đi kèm. Chạy python test.py để kiểm tra. test.cjs dành riêng cho báo cáo mẫu nội bộ.

Mở RobloxRadar.html bằng Chrome hoặc Edge. Không cần máy chủ. Bấm tên video để xem giờ Việt Nam, lịch sử và đặt hai lời kể cạnh nhau. Bấm ☆ để lưu trong trình duyệt trên máy này. Nút CSV xuất toàn bộ kết quả đang lọc, kể cả các trang sau.

## Quét lại

- Scan.cmd quét một lần và mở báo cáo.
- Watch.cmd quét ngay rồi lặp mỗi giờ khi cửa sổ còn mở. Dừng bằng cách đóng cửa sổ. Nhấn F5 trên trang sau lần quét mới. Chỉ chạy một cửa sổ quét tại một thời điểm.
- Dùng Python 3.11+, biến môi trường YOUTUBE_API_KEY và kết nối mạng. Không đưa khóa vào tệp HTML. Với danh sách ban đầu mỗi lượt quét thường gọi khoảng 50 yêu cầu Data API, chưa tính lần thử lại. Kiểm tra hạn mức của project nếu chạy thường xuyên.
- Sửa channels.txt theo dạng EN hoặc VI và tên kênh. Bỏ một kênh sẽ ẩn kênh ở lần dựng báo cáo tiếp theo. Dữ liệu đã lưu vẫn còn trong history.json. Sao lưu file đó để giữ lịch sử.
- Lấy tối đa 50 video gần nhất mỗi kênh, 100 cho Gneef, GeloStories98 và KBcomeback, giữ video công khai dài 20–180 giây. Những lần quét lỗi có thể giữ lại số liệu cũ, trang ghi chú thời điểm. Kho lịch sử không phải toàn bộ danh mục YouTube.
- Dựng lại ngoại tuyến bằng radar.py --offline. Dữ liệu lời kể được ghép theo ID từ kho corpus_1000 và các file compare_*.json trong research/kai_kb_top. Quét mới chỉ lấy thông tin công khai, không tải thêm phim hoặc phụ đề. Báo cáo có lời kể tham khảo, chỉ dùng nội bộ.
- Tăng 1h, 24h và 72h cần mốc quét tương ứng. Nếu chỉ quét mỗi ngày thì sẽ không có mốc 1h. Xem chi tiết để biết khoảng đo thực tế. So sánh chủ đề là gợi ý rà trùng thủ công, riêng Tangled và Tóc RỐI vào nhau đã đối chiếu nội dung.

