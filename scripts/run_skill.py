#!/usr/bin/env python3
"""Python runner and input validator for ads-tiktok-spark-video-testing."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
