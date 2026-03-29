# update-proof-log.ps1
# Runs the finance skill demo and syncs proof_log.json to the site public directory.
#
# Usage (from any directory):
#   pwsh repos\clawshow-finance-skill\scripts\update-proof-log.ps1
#
# Or from within clawshow-finance-skill:
#   pwsh scripts\update-proof-log.ps1

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

# ── paths ──────────────────────────────────────────────────────────────────
$ScriptDir   = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillDir    = Split-Path -Parent $ScriptDir                  # clawshow-finance-skill/
$WorkspaceDir = Split-Path -Parent (Split-Path -Parent $SkillDir)  # ClawShow-Workspace/

$DemoScript   = Join-Path $SkillDir "demo.py"
$SourceJson   = Join-Path $SkillDir "proof_log.json"
# Primary target: clawshow-site (official engineering repo)
$TargetJson   = Join-Path $WorkspaceDir "repos\clawshow-site\public\proof_log.json"
# Secondary target: clawshow-site-aistudio (kept in sync for local dev convenience)
$TargetJson2  = Join-Path $WorkspaceDir "repos\clawshow-site-aistudio\public\proof_log.json"

# ── step 1: verify demo.py exists ──────────────────────────────────────────
if (-not (Test-Path $DemoScript)) {
    Write-Error "FAIL: demo.py not found at: $DemoScript"
    exit 1
}

# ── step 2: run demo.py ────────────────────────────────────────────────────
Write-Host ""
Write-Host "--- Running demo.py ---"
Push-Location $SkillDir
try {
    python demo.py
    if ($LASTEXITCODE -ne 0) {
        Write-Error "FAIL: demo.py exited with code $LASTEXITCODE"
        exit 1
    }
} finally {
    Pop-Location
}

# ── step 3: verify proof_log.json was generated ────────────────────────────
if (-not (Test-Path $SourceJson)) {
    Write-Error "FAIL: proof_log.json was not generated at: $SourceJson"
    exit 1
}

# ── step 4: validate JSON ──────────────────────────────────────────────────
Write-Host ""
Write-Host "--- Validating JSON ---"
python -m json.tool $SourceJson | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Error "FAIL: proof_log.json is not valid JSON"
    exit 1
}
Write-Host "JSON valid."

# ── step 5: ensure primary target directory exists ─────────────────────────
$TargetDir = Split-Path -Parent $TargetJson
if (-not (Test-Path $TargetDir)) {
    Write-Error "FAIL: primary target directory not found: $TargetDir"
    Write-Host "  -> Confirm that clawshow-site/public/ exists."
    exit 1
}

# ── step 6: copy to primary target (clawshow-site) ─────────────────────────
Copy-Item -Path $SourceJson -Destination $TargetJson -Force
$UpdatedTime = (Get-Item $TargetJson).LastWriteTime.ToString("yyyy-MM-dd HH:mm:ss")

Write-Host ""
Write-Host "--- Sync complete ---"
Write-Host "  Source  : $SourceJson"
Write-Host "  Primary : $TargetJson"
Write-Host "  Updated : $UpdatedTime"

# ── step 7: copy to secondary target (clawshow-site-aistudio) if it exists ─
$TargetDir2 = Split-Path -Parent $TargetJson2
if (Test-Path $TargetDir2) {
    Copy-Item -Path $SourceJson -Destination $TargetJson2 -Force
    Write-Host "  Secondary: $TargetJson2 (synced)"
} else {
    Write-Host "  Secondary: clawshow-site-aistudio/public/ not found, skipped"
}

Write-Host ""
Write-Host "OK: proof_log.json is ready for the site."
exit 0
