param([string]$RainedPath, [switch]$Check)
$ErrorActionPreference='Stop'
if(!$RainedPath){
 $matches=@(Get-Item "$env:USERPROFILE/Desktop/*/rained_v2.5.1_win-x64/Rained.Console.exe" -ErrorAction SilentlyContinue)
 if($matches.Count -ne 1){throw 'Specify -RainedPath with the installed Rained.Console.exe path.'}
 $RainedPath=$matches[0].FullName
}
$room=Join-Path $PSScriptRoot 'editor/FG_N04.txt'
$data=Join-Path $PSScriptRoot 'work/data'
$localApp=Join-Path $PSScriptRoot 'work/app'
if($Check){
 $lines=& $RainedPath --app-data $localApp --data $data --no-autoloads --param "room=$room" --script (Join-Path $PSScriptRoot 'verify.lua') $room
 $lines
 if($LASTEXITCODE -or !($lines -match 'N04_CHECK_OK')){throw 'N04 editor verification failed'}
}else{
 & $RainedPath --app-data $localApp --data $data --new-instance --no-splash-screen $room
}

