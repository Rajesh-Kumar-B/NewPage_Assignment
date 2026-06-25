param(
    [switch]$ApiOnly,
    [switch]$UIOnly
)

$ErrorActionPreference = "Continue"

$timestamp = Get-Date -Format "yyyy-MM-dd_HHmmss"
$report_dir = "test_reports\$timestamp"

New-Item -ItemType Directory -Path $report_dir -Force | Out-Null

$overallExit = 0

if (-not $UIOnly) {
    Write-Host "`n========== RUNNING API TESTS ==========" -ForegroundColor Cyan
    & python -m pytest tests/api -v `
        --junit-xml="$report_dir\api_results.xml" `
        --html="$report_dir\api_report.html" `
        --self-contained-html 2>&1 | Tee-Object -FilePath "$report_dir\api_output.log"
    $apiExit = $LASTEXITCODE
    if ($apiExit -ne 0) {
        $overallExit = $apiExit
    }
}

if (-not $ApiOnly) {
    Write-Host "`n========== RUNNING UI TESTS ==========" -ForegroundColor Cyan
    & python -m pytest tests/ui -v `
        --junit-xml="$report_dir\ui_results.xml" `
        --html="$report_dir\ui_report.html" `
        --self-contained-html 2>&1 | Tee-Object -FilePath "$report_dir\ui_output.log"
    $uiExit = $LASTEXITCODE
    if ($uiExit -ne 0 -and $overallExit -eq 0) {
        $overallExit = $uiExit
    }
}

Write-Host "`n========== TEST RUN COMPLETE ==========" -ForegroundColor Green
Write-Host "Reports saved to: $report_dir" -ForegroundColor Green

if ($overallExit -ne 0) {
    exit $overallExit
}