param([switch]$RebuildMusic,[switch]$RebuildPlates)
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$env:PYTHONUTF8 = '1'
New-Item -ItemType Directory -Force renders,evidence | Out-Null
if ($RebuildPlates) {
    node layout.mjs
    if ($LASTEXITCODE) {throw 'Browser layout failed'}
}
if ($RebuildMusic) {
    python score.py
    if ($LASTEXITCODE) {throw 'Score failed'}
}
python plan.py
if ($LASTEXITCODE) {throw 'Planning failed'}
python mix_audio.py plan.json
if ($LASTEXITCODE) {throw 'Mix failed'}
python film.py render
if ($LASTEXITCODE) {throw 'Render failed'}
python check_delivery.py plan.json --video renders/Dragon-Codex-Boot-Glasswing-White.mp4 --mix-report evidence/audio-mix.json
if ($LASTEXITCODE) {throw 'QA failed'}
