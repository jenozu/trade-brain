# Creates isolated worktrees at the recovery branches. Read-only toward GitHub (fetch only).
# Usage: powershell -ExecutionPolicy Bypass -File setup_worktrees.ps1 -Root C:\path\to\Trading
# Expects clones at $Root\trade-alerts and $Root\topstep (or pass -TopstepClone / -TradeBrainClone).
param(
  [Parameter(Mandatory = $true)][string]$Root,
  [string]$AlertsClone = "$Root\trade-alerts",
  [string]$TopstepClone = "$Root\topstep",
  [string]$TradeBrainClone = "$Root\trade-brain"
)
$ErrorActionPreference = 'Stop'
$wt = Join-Path $Root 'wt'
New-Item -ItemType Directory -Force $wt | Out-Null
$map = @(
  @{ clone = $AlertsClone;  name = 'b02-provenance'; branch = 'recovery/b02-provenance-fix-0ba4b3d' },
  @{ clone = $AlertsClone;  name = 'b02-d1-d2';      branch = 'recovery/b02-d1-d2-WIP-unverified-cb2be18' },
  @{ clone = $AlertsClone;  name = 'b03-verify';     branch = 'recovery/b03-verify-f84d850' },
  @{ clone = $AlertsClone;  name = 'b03-recon';      branch = 'recovery/b03-recon-trial-WIP-unverified-cc97735' },
  @{ clone = $AlertsClone;  name = 'b06a-contract';  branch = 'recovery/b06a-contract-e8d8a26' },
  @{ clone = $TopstepClone; name = 'b06b-fix';       branch = 'recovery/b06b-fix-c1639d6' },
  @{ clone = $TopstepClone; name = 'b06c-fix2';      branch = 'recovery/b06c-fix2-067ee81' },
  @{ clone = $TopstepClone; name = 'b06-integration'; branch = 'recovery/b06-integration-1060835' },
  @{ clone = $TopstepClone; name = 'b07-binding';    branch = 'recovery/b07-binding-WIP-unverified-448d624' }
)
foreach ($c in $map | Select-Object -ExpandProperty clone -Unique) { git -C $c fetch origin --prune }
foreach ($m in $map) {
  $dir = Join-Path $wt $m.name
  if (Test-Path $dir) { Write-Host "exists: $dir"; continue }
  # core.autocrlf=false keeps LF so Windows-only CRLF artifacts do not mask real results
  git -C $m.clone -c core.autocrlf=false worktree add --detach $dir "origin/$($m.branch)"
  Write-Host ("{0} -> {1} @ {2}" -f $m.name, $m.branch, (git -C $dir rev-parse HEAD))
}
Write-Host "Done. Never push from these worktrees without owner approval."
