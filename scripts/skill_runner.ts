import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "131",
  "slug": "ads-tiktok-spark-video-testing",
  "title": "Thử nghiệm TikTok Spark Ads và ma trận biến thể Hook 3 giây",
  "description": "Xây dựng quy trình test video TikTok Ads chuẩn khoa học: sử dụng Spark Ads giữ nguyên tương tác tự nhiên, thiết kế ma trận biến thể Hook 3 giây và đánh giá theo 2s/6s View Rate, CTR và CPA.",
  "category": "Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin sản phẩm & Chân dung khách hàng",
      "detail": "3 nỗi đau lớn nhất (Pain Points) và 3 lợi ích cốt lõi (USP) của sản phẩm."
    },
    {
      "field": "Danh sách video gốc & Mã Spark Ads",
      "detail": "Video từ kênh thương hiệu hoặc mã Spark Ads (7/30/60/365 ngày) từ KOC kèm quyền thương mại."
    },
    {
      "field": "Mục tiêu chuyển đổi & CPA trần",
      "detail": "Sự kiện tối ưu (CompletePayment, SubmitForm, Click) và mức CPA tối đa chấp nhận được."
    },
    {
      "field": "Ngân sách test hàng tuần",
      "detail": "Ngân sách dành riêng cho việc thử nghiệm creative mới (thường 15%-20% tổng ngân sách TikTok)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xin mã Spark Ads và kiểm tra điều kiện video gốc",
      "actions": [
        "Hướng dẫn Creator bật 'Ad authorization' trên video TikTok, chọn thời hạn 60 hoặc 365 ngày và gửi mã Spark Ads.",
        "Kiểm tra video gốc không chứa nhạc bản quyền thương mại bị chặn chạy Ads, không có watermark nền tảng khác và không vi phạm từ ngữ cam kết quá mức."
      ]
    },
    {
      "stepTitle": "Thiết kế ma trận biến thể Hook 3 giây (1 Body x 3-4 Hooks)",
      "actions": [
        "Giữ nguyên phần thân video giải thích sản phẩm và CTA đã chứng minh hiệu quả.",
        "Sản xuất 3-4 đoạn mở đầu 3 giây khác nhau: (1) Hook câu hỏi chạm nỗi đau, (2) Hook kết quả trước-sau/Demo sốc, (3) Hook bóc phốt/so sánh, (4) Hook text + giọng đọc khẩn cấp."
      ]
    },
    {
      "stepTitle": "Cấu trúc chiến dịch Testing cô lập biến số",
      "actions": [
        "Tạo 1 chiến dịch ABO, đặt các biến thể Hook vào cùng 1 Ad Group (tối đa 3-5 video/Ad Group) với Broad Targeting (chỉ lọc Độ tuổi, Giới tính, Vị trí).",
        "Đặt ngân sách Ad Group tối thiểu 1x-2x CPA mục tiêu/ngày (hoặc dùng Split Test của TikTok) và tắt tính năng Pangle/Global App Bundle nếu chỉ muốn test trên feed TikTok."
      ]
    },
    {
      "stepTitle": "Đánh giá kết quả theo 3 tầng phễu sau 48-72 giờ",
      "actions": [
        "Tầng 1 (Thu hút): Kiểm tra 2-Second View Rate (>= 35%) và 6-Second View Rate (>= 15%). Video dưới ngưỡng này cắt bỏ hoặc thay Hook.",
        "Tầng 2 & 3 (Hành động & Chuyển đổi): Kiểm tra CTR (>= 1.0%) và CPA. Chỉ giữ lại Winning Ads đạt CPA <= mục tiêu để đưa sang chiến dịch Scale."
      ]
    },
    {
      "stepTitle": "Nhân bản Winning Spark Ads sang chiến dịch Scale",
      "actions": [
        "Đưa các video thắng vào chiến dịch CBO/Smart+ Campaign với ngân sách lớn hơn, giữ nguyên Post ID để tích lũy tương tác (like, comment bán hàng).",
        "Ghim bình luận tích cực hoặc seeding câu hỏi phổ biến ngay dưới video Spark Ads để tăng tỷ lệ chuyển đổi."
      ]
    }
  ],
  "rules": [
    "2-Second View Rate = 2-Second Video Views / Impressions (Mục tiêu >= 35%-40%).",
    "6-Second View Rate (Hook-to-Hold) = 6-Second Video Views / Impressions (Mục tiêu >= 15%-20%).",
    "Ngưỡng cắt lỗ khi test video: Đã chi tiêu >= 1.5x CPA mục tiêu mà chưa có chuyển đổi VÀ CTR < 0.7%."
  ],
  "pitfalls": [
    "Chạy video Non-Spark (Dark Post) cho nội dung review KOC làm mất cảm giác tự nhiên và không giữ được bình luận tích cực khi nhân nhóm.",
    "Nhồi 10-15 video vào cùng 1 Ad Group với ngân sách quá nhỏ, khiến 1-2 video đầu chiếm hết tiền và các video còn lại không được phân phối.",
    "Để bật vị trí hiển thị Pangle khi đang test video TikTok Feed, làm sai lệch CTR và mang về lượng click ảo."
  ],
  "checklist": [
    "Ma trận 4 kịch bản Hook 3 giây cho 1 nội dung thân video (kèm text overlay và voice-over).",
    "Bảng theo dõi kết quả Test Spark Ads (Impressions, 2s Rate, 6s Rate, CTR, CPC, CPA).",
    "Quy tắc giữ/tắt video sau 48-72 giờ dựa trên dữ liệu.",
    "Checklist kiểm tra mã Spark Ads (thời hạn, âm thanh bản quyền, bình luận ghim)."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
