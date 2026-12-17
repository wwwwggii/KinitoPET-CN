# Launch the CN pack, wait, screenshot the primary screen, then close the game.
param(
    [string]$Pack = 'C:\Users\717809\.gemini\antigravity\scratch\KinitoPET-CN\work\build\KinitoPET.cn.pck',
    [string]$Out  = 'C:\Users\717809\.gemini\antigravity\scratch\KinitoPET-CN\work\build\shot.png',
    [int]$Wait = 22
)
$exe = 'D:\Games\KinitoPET\KinitoPET\KinitoPET.exe'
$p = Start-Process -FilePath $exe -ArgumentList @('--main-pack', $Pack, '--windowed', '--resolution', '1280x720') -PassThru
Start-Sleep -Seconds $Wait

Add-Type -AssemblyName System.Windows.Forms, System.Drawing
$b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
$bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
$bmp.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()

try { $p.CloseMainWindow() | Out-Null } catch {}
Start-Sleep -Seconds 2
try { Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue } catch {}
Write-Output "saved $Out"
