param(
  [switch]$RunLive
)

$ErrorActionPreference = "Stop"

$SoraCli = "C:/Users/Administrator/.codex/skills/sora/scripts/sora.py"
$OutDir = Join-Path $PSScriptRoot "out"
$PromptFile = Join-Path $PSScriptRoot "sora-demo-prompt.txt"
$JsonOut = Join-Path $OutDir "sora-dry-run.json"
$Mp4Out = Join-Path $OutDir "sora-demo.mp4"

if (-not (Test-Path $SoraCli)) {
  throw "Sora CLI not found: $SoraCli"
}

$null = Get-Command python -ErrorAction SilentlyContinue
try {
  $PythonCheck = & python -c "import sys; print(sys.version)" 2>&1
} catch {
  throw "python is not available. Install Python 3 first, then rerun this script."
}

if ($LASTEXITCODE -ne 0) {
  throw "python is not available. Install Python 3 first, then rerun this script."
}

New-Item -ItemType Directory -Path $OutDir -Force | Out-Null

@"
Use case: internal demo clip
Primary request: A clean product shot of a matte black wireless mouse on a desk.
Scene/background: Minimal office desk, soft daylight.
Subject: Wireless mouse.
Action: Slow left-to-right slider move.
Camera: Medium close-up, steady motion.
Lighting/mood: Soft natural light, calm and premium.
Color palette: black, gray, light wood.
Style/format: realistic, commercial.
Timing/beats: smooth motion across 4 seconds.
Constraints: no logos, no text.
Avoid: flicker, jitter, distortion.
"@ | Set-Content -Encoding utf8 $PromptFile

if ($RunLive) {
  if (-not $env:OPENAI_API_KEY) {
    throw "OPENAI_API_KEY is not set. Set it before running with -RunLive."
  }

  & python $SoraCli create-and-poll `
    --model sora-2 `
    --prompt-file $PromptFile `
    --no-augment `
    --size 1280x720 `
    --seconds 4 `
    --download `
    --variant video `
    --out $Mp4Out

  if ($LASTEXITCODE -ne 0) {
    throw "Live run failed. Check OPENAI_API_KEY and network connectivity."
  }

  if (-not (Test-Path $Mp4Out)) {
    throw "Live run finished but output file not found: $Mp4Out"
  }

  Write-Output "Live run complete: $Mp4Out"
}
else {
  & python $SoraCli create `
    --prompt-file $PromptFile `
    --no-augment `
    --size 1280x720 `
    --seconds 4 `
    --dry-run `
    --json-out $JsonOut

  if ($LASTEXITCODE -ne 0) {
    throw "Dry-run failed. Ensure Python can execute the Sora CLI."
  }

  if (-not (Test-Path $JsonOut)) {
    throw "Dry-run finished but output file not found: $JsonOut"
  }

  Write-Output "Dry-run complete: $JsonOut"
}
