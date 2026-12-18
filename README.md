# Thử nghiệm TikTok Spark Ads và ma trận biến thể Hook 3 giây

> **Nhóm chuyên môn:** Quảng cáo Trả phí Đa kênh (Paid Ads & Growth) | **Kho độc lập:** `vbc-official/ads-tiktok-spark-video-testing` | **Giấy phép:** MIT

Xây dựng quy trình test video TikTok Ads chuẩn khoa học: sử dụng Spark Ads giữ nguyên tương tác tự nhiên, thiết kế ma trận biến thể Hook 3 giây và đánh giá theo 2s/6s View Rate, CTR và CPA.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thử nghiệm TikTok Spark Ads và ma trận biến thể Hook 3 giây** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Thương hiệu chạy TikTok Ads (Lead Gen, Web Conversion hoặc TikTok Shop) cần tìm ra Winning Video có CPA thấp trước khi đổ ngân sách lớn.
- Video quảng cáo có lượt hiển thị nhưng người xem lướt qua ngay trong 2 giây đầu (2s View Rate thấp).
- Cần khai thác video review thật của KOC/Creator thông qua mã Spark Ads để tăng độ tin cậy (Social Proof).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ads-tiktok-spark-video-testing` để thực hiện: Thử nghiệm TikTok Spark Ads và ma trận biến thể Hook 3 giây."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thử nghiệm TikTok Spark Ads và ma trận biến thể Hook 3 giây."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thử nghiệm TikTok Spark Ads và ma trận biến thể Hook 3 giây."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Cơ chế TikTok Spark Ads: lấy mã ủy quyền (Authorization Code) từ video tự nhiên trên kênh chính chủ hoặc kênh KOC để chạy quảng cáo.
- Hệ thống chỉ số Video Retention của TikTok Ads Manager: 2-Second Video Views, 6-Second Video Views, Average Watch Time, Video Completion Rate.
- Quy tắc phân bổ ngân sách thử nghiệm TikTok (ACO/Smart Creative hoặc CBO/ABO tách Ad Group) tránh kiệt sức sáng tạo (Creative Exhaustion).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin sản phẩm & Chân dung khách hàng** | 3 nỗi đau lớn nhất (Pain Points) và 3 lợi ích cốt lõi (USP) của sản phẩm. |
| **Danh sách video gốc & Mã Spark Ads** | Video từ kênh thương hiệu hoặc mã Spark Ads (7/30/60/365 ngày) từ KOC kèm quyền thương mại. |
| **Mục tiêu chuyển đổi & CPA trần** | Sự kiện tối ưu (CompletePayment, SubmitForm, Click) và mức CPA tối đa chấp nhận được. |
| **Ngân sách test hàng tuần** | Ngân sách dành riêng cho việc thử nghiệm creative mới (thường 15%-20% tổng ngân sách TikTok). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin sản phẩm & Chân dung khách hàng": "<3 nỗi đau lớn nhất (Pain Points) và 3 lợi ích cố>",
  "Danh sách video gốc & Mã Spark Ads": "<Video từ kênh thương hiệu hoặc mã Spark Ads (7/3>",
  "Mục tiêu chuyển đổi & CPA trần": "<Sự kiện tối ưu (CompletePayment, SubmitForm, Cli>",
  "Ngân sách test hàng tuần": "<Ngân sách dành riêng cho việc thử nghiệm creativ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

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

## 6. Công thức, Định mức & Quy tắc kiểm soát

- 2-Second View Rate = 2-Second Video Views / Impressions (Mục tiêu >= 35%-40%).
- 6-Second View Rate (Hook-to-Hold) = 6-Second Video Views / Impressions (Mục tiêu >= 15%-20%).
- Ngưỡng cắt lỗ khi test video: Đã chi tiêu >= 1.5x CPA mục tiêu mà chưa có chuyển đổi VÀ CTR < 0.7%.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chạy video Non-Spark (Dark Post) cho nội dung review KOC làm mất cảm giác tự nhiên và không giữ được bình luận tích cực khi nhân nhóm.
- [!] Nhồi 10-15 video vào cùng 1 Ad Group với ngân sách quá nhỏ, khiến 1-2 video đầu chiếm hết tiền và các video còn lại không được phân phối.
- [!] Để bật vị trí hiển thị Pangle khi đang test video TikTok Feed, làm sai lệch CTR và mang về lượng click ảo.

### Checklist đầu ra bắt buộc
- [ ] Ma trận 4 kịch bản Hook 3 giây cho 1 nội dung thân video (kèm text overlay và voice-over).
- [ ] Bảng theo dõi kết quả Test Spark Ads (Impressions, 2s Rate, 6s Rate, CTR, CPC, CPA).
- [ ] Quy tắc giữ/tắt video sau 48-72 giờ dựa trên dữ liệu.
- [ ] Checklist kiểm tra mã Spark Ads (thời hạn, âm thanh bản quyền, bình luận ghim).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ads-tiktok-spark-video-testing.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ads-tiktok-spark-video-testing` (Windows) hoặc `~/.gemini/config/plugins/ads-tiktok-spark-video-testing` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ads-tiktok-spark-video-testing/` vào `.agents/skills/ads-tiktok-spark-video-testing` hoặc `.claude/skills/ads-tiktok-spark-video-testing`.

### Cấu trúc tệp trong Repository
```text
ads-tiktok-spark-video-testing/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ads-tiktok-spark-video-testing/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
