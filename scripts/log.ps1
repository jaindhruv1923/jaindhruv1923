# Adds one line to the "daily log" on your GitHub profile, then commits and pushes it.
# Usage (from anywhere):
#   powershell -File "C:\Users\Admin\Desktop\dhruv\github-profile\scripts\log.ps1" "Built a Superset chart for weekly attendance"
# Keep it public-safe: no client or college names, no internal data, no links to internal tools.
param([Parameter(Mandatory = $true)][string]$Text)

$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
Set-Location $repo
git pull -q origin main

$readme = Join-Path $repo "README.md"
$content = [IO.File]::ReadAllText($readme)
$start = "<!--LOG:START-->"
$end = "<!--LOG:END-->"
$i = $content.IndexOf($start)
$j = $content.IndexOf($end)
if ($i -lt 0 -or $j -lt 0) { throw "log markers not found in README.md" }

$date = Get-Date -Format "yyyy-MM-dd"
$day = (Get-Date).ToString("ddd")
$clean = $Text.Trim() -replace '\|', '/'
$block = $content.Substring($i + $start.Length, $j - $i - $start.Length)
$lines = @($block -split "`r?`n" | Where-Object { $_ -match '^\| `' })
$lines = @("| ``$date`` $day | $clean |") + $lines | Select-Object -First 7

$table = "`n| day | what I worked on |`n|:--|:--|`n" + ($lines -join "`n") + "`n"
$content = $content.Substring(0, $i + $start.Length) + $table + $content.Substring($j)
[IO.File]::WriteAllText($readme, $content, (New-Object System.Text.UTF8Encoding($false)))

git add README.md
git commit -q -m "log: $date"
git push -q origin HEAD:main
Write-Host "Logged on your profile: $date  $clean"
