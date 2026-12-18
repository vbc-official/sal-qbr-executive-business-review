<#
.SYNOPSIS
PowerShell runner for standalone skill repository sal-qbr-executive-business-review.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sal-qbr-executive-business-review'
)

$ErrorActionPreference = 'Stop'
$SkillId = '366'
$SkillSlug = 'sal-qbr-executive-business-review'
$RepoUrl = 'https://github.com/vbc-official/sal-qbr-executive-business-review.git'

$RequiredInputs = @(
    @{ Field = 'Baseline & Realized ROI Data'; Detail = 'Original business case targets compared against actual product outcomes achieved.' },
    @{ Field = 'Adoption & Benchmark Metrics'; Detail = 'Departmental adoption rates, top power users, and anonymized peer benchmarks.' },
    @{ Field = 'Support & Product Alignment'; Detail = 'Summary of resolved issues, upcoming relevant roadmap items, and open requests.' },
    @{ Field = 'Customer Strategic Initiatives'; Detail = 'Upcoming company goals, org changes, or expansion opportunities for next quarter.' }
)
$Checklist = @(
    'Executive QBR deck (8-12 slides max) anchored to realized ROI and peer benchmarks.',
    'Pre-QBR Champion alignment notes and 48-hour pre-read email.',
    'Mutual 90-Day Success Plan with named customer and vendor owners.',
    '24-hour post-QBR executive summary and CRM strategic update.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Running Executive Quarterly Business Reviews (QBRs) That Prove Value'
            Category = 'Sales, CRM & Customer Success'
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
