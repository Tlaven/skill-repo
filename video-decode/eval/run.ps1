# 只检查参数解析。隔离工具目录并禁止下载，避免调用本机模型或 GPU。
$scriptPath = Join-Path (Split-Path $PSScriptRoot -Parent) 'scripts/gpu_asr_constme.py'
$toolRoot = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString('N'))
$offline = @('--audio', 'sample.wav', '--tool-root', $toolRoot, '--no-download')

# 参数缺失和离线缺工具都返回 2，需同时检查报错位置。
$missing = & python -I -B $scriptPath @offline 2>&1
if ($LASTEXITCODE -ne 2 -or ($missing -join "`n") -notmatch 'required:.*--lang') {
    throw "Expected a missing --lang error. Got $missing"
}
foreach ($language in 'en', 'zh') {
    $parsed = & python -I -B $scriptPath @offline --lang $language 2>&1
    if ($LASTEXITCODE -ne 2 -or ($parsed -join "`n") -notmatch '\[tool\].*main\.exe') {
        throw "Expected --lang $language to reach the offline tool check. Got $parsed"
    }
}
Write-Output 'PASS GPU ASR requires --lang and accepts en and zh offline.'
