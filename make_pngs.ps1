$chrome = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$svgDir = "C:\Users\DhananjaiahMaroju\Downloads\TIF\covers"
$pngDir = "C:\Users\DhananjaiahMaroju\Downloads\TIF\covers\png"

$svgs = Get-ChildItem "$svgDir\*.svg"
foreach ($svg in $svgs) {
    $name = [System.IO.Path]::GetFileNameWithoutExtension($svg.Name)
    $pngOut = "$pngDir\$name.png"
    $uri = "file:///" + $svg.FullName.Replace("\", "/")
    Write-Host "Converting $($svg.Name)..."
    & $chrome --headless=old --disable-gpu --no-sandbox --screenshot="$pngOut" --window-size=600,400 --force-device-scale-factor=1 $uri 2>$null
    Start-Sleep -Milliseconds 1200
}
Write-Host "All done."
Get-ChildItem "$pngDir\*.png" | Select-Object Name, @{n='KB';e={[math]::Round($_.Length/1KB,1)}} | Format-Table -AutoSize
