# Reproduces the hosted Windows provenance job on a fresh CRLF-converting clone of a branch.
# The hosted job failed at PR52 244baec because core.autocrlf=true converts src/structure.py.
# Usage: powershell -File provenance_crlf_check.ps1 -Repo <path-to-trade-alerts-clone> -Ref origin/recovery/b02-d1-d2-WIP-unverified-cb2be18 -Out <results_dir>
# Needs a venv with requirements installed via `python -m pip` (see LOCAL_EXECUTION.md).
param(
  [Parameter(Mandatory = $true)][string]$Repo,
  [Parameter(Mandatory = $true)][string]$Ref,
  [Parameter(Mandatory = $true)][string]$Out,
  [string]$Python = 'python'
)
$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force $Out | Out-Null
$tmp = Join-Path ([IO.Path]::GetTempPath()) ("crlf-" + [guid]::NewGuid().ToString('N'))
git -c core.autocrlf=true clone --quiet --no-checkout $Repo $tmp
git -C $tmp config core.autocrlf true
git -C $tmp checkout --quiet $Ref
$env:GIT_AUTHOR_NAME = 'CI Fixture'; $env:GIT_AUTHOR_EMAIL = 'ci-fixture@example.invalid'
$env:GIT_COMMITTER_NAME = 'CI Fixture'; $env:GIT_COMMITTER_EMAIL = 'ci-fixture@example.invalid'
$head = git -C $tmp rev-parse HEAD
$bytes = [IO.File]::ReadAllBytes((Join-Path $tmp 'src\structure.py'))
$hasCrlf = ($bytes -contains 13)
Push-Location $tmp
& $Python -m pytest -q tests/test_isolated_cache_replay.py tests/test_linked_derivation.py tests/test_isolated_rollover_check.py tests/test_isolated_feature_build.py 2>&1 | Tee-Object -FilePath (Join-Path $Out 'provenance_crlf.log')
$rc = $LASTEXITCODE
Pop-Location
@{ ref = $Ref; head = $head; structure_py_has_crlf = $hasCrlf; pytest_exit = $rc } | ConvertTo-Json | Set-Content (Join-Path $Out 'provenance_crlf.json')
Remove-Item -Recurse -Force $tmp
exit $rc
