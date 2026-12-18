<#
.SYNOPSIS
PowerShell runner for standalone skill repository ads-tiktok-spark-video-testing.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ads-tiktok-spark-video-testing'
)

$ErrorActionPreference = 'Stop'
$SkillId = '131'
$SkillSlug = 'ads-tiktok-spark-video-testing'
$RepoUrl = 'https://github.com/vbc-official/ads-tiktok-spark-video-testing.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin sản phẩm & Chân dung khách hàng'; Detail = '3 nỗi đau lớn nhất (Pain Points) và 3 lợi ích cốt lõi (USP) của sản phẩm.' },
    @{ Field = 'Danh sách video gốc & Mã Spark Ads'; Detail = 'Video từ kênh thương hiệu hoặc mã Spark Ads (7/30/60/365 ngày) từ KOC kèm quyền thương mại.' },
    @{ Field = 'Mục tiêu chuyển đổi & CPA trần'; Detail = 'Sự kiện tối ưu (CompletePayment, SubmitForm, Click) và mức CPA tối đa chấp nhận được.' },
    @{ Field = 'Ngân sách test hàng tuần'; Detail = 'Ngân sách dành riêng cho việc thử nghiệm creative mới (thường 15%-20% tổng ngân sách TikTok).' }
)
$Checklist = @(
    'Ma trận 4 kịch bản Hook 3 giây cho 1 nội dung thân video (kèm text overlay và voice-over).',
    'Bảng theo dõi kết quả Test Spark Ads (Impressions, 2s Rate, 6s Rate, CTR, CPC, CPA).',
    'Quy tắc giữ/tắt video sau 48-72 giờ dựa trên dữ liệu.',
    'Checklist kiểm tra mã Spark Ads (thời hạn, âm thanh bản quyền, bình luận ghim).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thử nghiệm TikTok Spark Ads và ma trận biến thể Hook 3 giây'
            Category = 'Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
