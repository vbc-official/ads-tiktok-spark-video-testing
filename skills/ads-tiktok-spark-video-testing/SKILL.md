---
name: ads-tiktok-spark-video-testing
description: >-
  Kích hoạt khi: Thương hiệu chạy TikTok Ads (Lead Gen, Web Conversion hoặc TikTok Shop) cần tìm ra Winning Video có CPA thấp trước khi đổ ngân sách lớn. Xây dựng quy trình test video TikTok Ads chuẩn khoa học: sử dụng Spark Ads giữ nguyên tương tác tự nhiên, thiết kế ma trận biến thể Hook 3 giây và đánh giá theo 2s/6s View Rate, CTR và CPA. Đầu ra: Ma trận 4 kịch bản Hook 3 giây cho 1 nội dung thân video (kèm text overlay và voice-over).
---

# Thử nghiệm TikTok Spark Ads và ma trận biến thể Hook 3 giây

> **Nhóm chuyên môn:** Quảng cáo Trả phí Đa kênh (Paid Ads & Growth) | **Repository:** `vbc-official/ads-tiktok-spark-video-testing`

## 1. Khi nào kích hoạt
- Thương hiệu chạy TikTok Ads (Lead Gen, Web Conversion hoặc TikTok Shop) cần tìm ra Winning Video có CPA thấp trước khi đổ ngân sách lớn.
- Video quảng cáo có lượt hiển thị nhưng người xem lướt qua ngay trong 2 giây đầu (2s View Rate thấp).
- Cần khai thác video review thật của KOC/Creator thông qua mã Spark Ads để tăng độ tin cậy (Social Proof).

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Cơ chế TikTok Spark Ads: lấy mã ủy quyền (Authorization Code) từ video tự nhiên trên kênh chính chủ hoặc kênh KOC để chạy quảng cáo.
- Hệ thống chỉ số Video Retention của TikTok Ads Manager: 2-Second Video Views, 6-Second Video Views, Average Watch Time, Video Completion Rate.
- Quy tắc phân bổ ngân sách thử nghiệm TikTok (ACO/Smart Creative hoặc CBO/ABO tách Ad Group) tránh kiệt sức sáng tạo (Creative Exhaustion).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin sản phẩm & Chân dung khách hàng** | 3 nỗi đau lớn nhất (Pain Points) và 3 lợi ích cốt lõi (USP) của sản phẩm. |
| **Danh sách video gốc & Mã Spark Ads** | Video từ kênh thương hiệu hoặc mã Spark Ads (7/30/60/365 ngày) từ KOC kèm quyền thương mại. |
| **Mục tiêu chuyển đổi & CPA trần** | Sự kiện tối ưu (CompletePayment, SubmitForm, Click) và mức CPA tối đa chấp nhận được. |
| **Ngân sách test hàng tuần** | Ngân sách dành riêng cho việc thử nghiệm creative mới (thường 15%-20% tổng ngân sách TikTok). |

## 4. Quy trình thực hiện từng bước
### Bước 1: Xin mã Spark Ads và kiểm tra điều kiện video gốc
  - Hướng dẫn Creator bật 'Ad authorization' trên video TikTok, chọn thời hạn 60 hoặc 365 ngày và gửi mã Spark Ads.
  - Kiểm tra video gốc không chứa nhạc bản quyền thương mại bị chặn chạy Ads, không có watermark nền tảng khác và không vi phạm từ ngữ cam kết quá mức.

### Bước 2: Thiết kế ma trận biến thể Hook 3 giây (1 Body x 3-4 Hooks)
  - Giữ nguyên phần thân video giải thích sản phẩm và CTA đã chứng minh hiệu quả.
  - Sản xuất 3-4 đoạn mở đầu 3 giây khác nhau: (1) Hook câu hỏi chạm nỗi đau, (2) Hook kết quả trước-sau/Demo sốc, (3) Hook bóc phốt/so sánh, (4) Hook text + giọng đọc khẩn cấp.

### Bước 3: Cấu trúc chiến dịch Testing cô lập biến số
  - Tạo 1 chiến dịch ABO, đặt các biến thể Hook vào cùng 1 Ad Group (tối đa 3-5 video/Ad Group) với Broad Targeting (chỉ lọc Độ tuổi, Giới tính, Vị trí).
  - Đặt ngân sách Ad Group tối thiểu 1x-2x CPA mục tiêu/ngày (hoặc dùng Split Test của TikTok) và tắt tính năng Pangle/Global App Bundle nếu chỉ muốn test trên feed TikTok.

### Bước 4: Đánh giá kết quả theo 3 tầng phễu sau 48-72 giờ
  - Tầng 1 (Thu hút): Kiểm tra 2-Second View Rate (>= 35%) và 6-Second View Rate (>= 15%). Video dưới ngưỡng này cắt bỏ hoặc thay Hook.
  - Tầng 2 & 3 (Hành động & Chuyển đổi): Kiểm tra CTR (>= 1.0%) và CPA. Chỉ giữ lại Winning Ads đạt CPA <= mục tiêu để đưa sang chiến dịch Scale.

### Bước 5: Nhân bản Winning Spark Ads sang chiến dịch Scale
  - Đưa các video thắng vào chiến dịch CBO/Smart+ Campaign với ngân sách lớn hơn, giữ nguyên Post ID để tích lũy tương tác (like, comment bán hàng).
  - Ghim bình luận tích cực hoặc seeding câu hỏi phổ biến ngay dưới video Spark Ads để tăng tỷ lệ chuyển đổi.

## 5. Công thức & Quy tắc kiểm soát
- 2-Second View Rate = 2-Second Video Views / Impressions (Mục tiêu >= 35%-40%).
- 6-Second View Rate (Hook-to-Hold) = 6-Second Video Views / Impressions (Mục tiêu >= 15%-20%).
- Ngưỡng cắt lỗ khi test video: Đã chi tiêu >= 1.5x CPA mục tiêu mà chưa có chuyển đổi VÀ CTR < 0.7%.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Chạy video Non-Spark (Dark Post) cho nội dung review KOC làm mất cảm giác tự nhiên và không giữ được bình luận tích cực khi nhân nhóm.
- [!] Nhồi 10-15 video vào cùng 1 Ad Group với ngân sách quá nhỏ, khiến 1-2 video đầu chiếm hết tiền và các video còn lại không được phân phối.
- [!] Để bật vị trí hiển thị Pangle khi đang test video TikTok Feed, làm sai lệch CTR và mang về lượng click ảo.

### Checklist đầu ra bắt buộc
- [ ] Ma trận 4 kịch bản Hook 3 giây cho 1 nội dung thân video (kèm text overlay và voice-over).
- [ ] Bảng theo dõi kết quả Test Spark Ads (Impressions, 2s Rate, 6s Rate, CTR, CPC, CPA).
- [ ] Quy tắc giữ/tắt video sau 48-72 giờ dựa trên dữ liệu.
- [ ] Checklist kiểm tra mã Spark Ads (thời hạn, âm thanh bản quyền, bình luận ghim).
