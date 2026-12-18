#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="131"
SKILL_SLUG="ads-tiktok-spark-video-testing"
REPO_URL="https://github.com/vbc-official/ads-tiktok-spark-video-testing.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin sản phẩm & Chân dung khách hàng" "3 nỗi đau lớn nhất (Pain Points) và 3 lợi ích cốt lõi (USP) của sản phẩm."
  printf '  - %s: %s\n' "Danh sách video gốc & Mã Spark Ads" "Video từ kênh thương hiệu hoặc mã Spark Ads (7/30/60/365 ngày) từ KOC kèm quyền thương mại."
  printf '  - %s: %s\n' "Mục tiêu chuyển đổi & CPA trần" "Sự kiện tối ưu (CompletePayment, SubmitForm, Click) và mức CPA tối đa chấp nhận được."
  printf '  - %s: %s\n' "Ngân sách test hàng tuần" "Ngân sách dành riêng cho việc thử nghiệm creative mới (thường 15%-20% tổng ngân sách TikTok)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Ma trận 4 kịch bản Hook 3 giây cho 1 nội dung thân video (kèm text overlay và voice-over)."
  printf '%s\n' "2. [ ] Bảng theo dõi kết quả Test Spark Ads (Impressions, 2s Rate, 6s Rate, CTR, CPC, CPA)."
  printf '%s\n' "3. [ ] Quy tắc giữ/tắt video sau 48-72 giờ dựa trên dữ liệu."
  printf '%s\n' "4. [ ] Checklist kiểm tra mã Spark Ads (thời hạn, âm thanh bản quyền, bình luận ghim)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
