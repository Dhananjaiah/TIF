$chrome = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$svgDir = "C:\Users\DhananjaiahMaroju\Downloads\TIF\covers"
$pngDir = "C:\Users\DhananjaiahMaroju\Downloads\TIF\covers\png"

$files = @(
    "course-ansible-offline.svg",
    "course-github-actions-telugu.svg",
    "course-gitlab-cicd.svg",
    "course-agile-scrum.svg",
    "course-bash-scripting.svg",
    "course-kubernetes-advanced.svg",
    "course-azure-cloud.svg",
    "course-devops-project-jobready.svg"
)

foreach ($fname in $files) {
    $svg = Join-Path $svgDir $fname
    $name = [System.IO.Path]::GetFileNameWithoutExtension($fname)
    $pngOut = "$pngDir\$name.png"
    $uri = "file:///" + $svg.Replace("\", "/")
    Write-Host "Converting $fname..."
    & $chrome --headless=old --disable-gpu --no-sandbox --screenshot="$pngOut" --window-size=600,400 --force-device-scale-factor=1 $uri 2>$null
    Start-Sleep -Milliseconds 1200
}

Write-Host "`nAll done. Sizes:"
Get-ChildItem "$pngDir\course-*.png" | Select-Object Name, @{n='KB';e={[math]::Round($_.Length/1KB,1)}} | Sort-Object Name | Format-Table -AutoSize
