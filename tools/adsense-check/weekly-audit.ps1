# Weekly AdSense audit, run by Windows Task Scheduler (task "SarkariNaukri AdSense audit").
# Audits the live site and keeps a dated report in Documents\adsense-audit.
# If the audit finds an ERROR (or cannot run), the report is also copied to the
# Desktop and opened in Notepad so it is noticed.

param([switch]$Force)
$ErrorActionPreference = 'Continue'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$logDir = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'adsense-audit'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$stamp = Get-Date -Format 'yyyy-MM-dd'
$log = Join-Path $logDir "audit-$stamp.txt"

# The task fires on Monday 9:00 and at login (to catch up when the PC was off on Monday).
# Run at most once a week: skip if an audit already ran in the last 6 days.
if (-not $Force) {
    $recent = Get-ChildItem -Path $logDir -Filter 'audit-*.txt' -ErrorAction SilentlyContinue |
        Where-Object { $_.LastWriteTime -gt (Get-Date).AddDays(-6) }
    if ($recent) { exit 0 }
}

$node = (Get-Command node -ErrorAction SilentlyContinue).Source
if (-not $node) { $node = 'C:\Program Files\nodejs\node.exe' }

function Invoke-Audit {
    Push-Location $here
    try {
        $out = & $node 'check-adsense.mjs' 'https://www.sarkarinaukriresult.online' 2>&1 | Out-String
        return @{ Code = $LASTEXITCODE; Text = $out }
    } finally { Pop-Location }
}

$result = Invoke-Audit
# A network hiccup (PC just woke up, Wi-Fi not ready) looks like a failure: retry once
if ($result.Code -ne 0 -and $result.Text -match 'fetch failed|ENOTFOUND|ETIMEDOUT|ECONNRESET|Is the site running') {
    Start-Sleep -Seconds 120
    $result = Invoke-Audit
}

$header = "SarkariNaukri AdSense audit - $(Get-Date -Format 'dd MMM yyyy HH:mm')`r`nExit code: $($result.Code) (0 = PASS, 1 = errors found)`r`n`r`n"
Set-Content -Path $log -Value ($header + $result.Text) -Encoding UTF8

if ($result.Code -ne 0) {
    $desk = Join-Path ([Environment]::GetFolderPath('Desktop')) "AdSense audit FAILED $stamp.txt"
    Copy-Item $log $desk -Force
    Start-Process notepad.exe $desk
}
