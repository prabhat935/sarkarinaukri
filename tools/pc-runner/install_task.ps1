<#
Registers (or removes) a Windows scheduled task that runs run_blocked_sources.py every 30 minutes
while you are signed in. It runs hidden (pythonw), starts a missed run as soon as the PC wakes,
and never runs two copies at once.

    powershell -ExecutionPolicy Bypass -File install_task.ps1            install / update
    powershell -ExecutionPolicy Bypass -File install_task.ps1 -Minutes 20
    powershell -ExecutionPolicy Bypass -File install_task.ps1 -Remove
#>
param([int]$Minutes = 30, [switch]$Remove)
$name = 'SarkariNaukri PC runner'
if ($Remove) {
    Unregister-ScheduledTask -TaskName $name -Confirm:$false -ErrorAction SilentlyContinue
    Write-Host "Removed '$name'"; return
}
$pyw = (Get-Command pythonw.exe -ErrorAction SilentlyContinue).Source
if (-not $pyw) { throw 'pythonw.exe not found on PATH. Install Python 3 or add it to PATH.' }
$script = Join-Path $PSScriptRoot 'run_blocked_sources.py'
$action = New-ScheduledTaskAction -Execute $pyw -Argument "`"$script`"" -WorkingDirectory $PSScriptRoot
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes $Minutes)
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 10)
Register-ScheduledTask -TaskName $name -Action $action -Trigger $trigger -Settings $settings -Force | Out-Null
Write-Host "Installed '$name': every $Minutes minutes, using $pyw"
Write-Host "Log: $HOME\sarkari-pc-runner.log"
