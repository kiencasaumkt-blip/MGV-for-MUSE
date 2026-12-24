[CmdletBinding()]
param([switch]$GlobalSkill,[switch]$Tools,[switch]$Models)
$ErrorActionPreference='Stop'
$root=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
if($GlobalSkill){
 $dest=Join-Path $HOME '.gemini\config\skills\motion-video-8-1'
 if(!(Test-Path -LiteralPath $dest)){
   New-Item -Type Directory -Path (Split-Path $dest) -Force | Out-Null
   Copy-Item -LiteralPath $root -Destination $dest -Recurse
   Write-Output "Installed $dest"
 }elseif((Resolve-Path $dest).Path -ne $root){Write-Output "Existing global skill preserved. Use this workspace version with AGENTS.md: $root"}
}
if(!$Tools -and !$Models){return}
function Update-NeonPath {
 $env:Path=[Environment]::GetEnvironmentVariable('Path','Machine')+';'+[Environment]::GetEnvironmentVariable('Path','User')+';'+$env:Path
}
function Install-NeonPrerequisite([string]$package) {
 if(!(Get-Command winget.exe -ErrorAction SilentlyContinue)){ throw "Missing $package. Install from official provider then re-run setup." }
 & winget.exe install --id $package --exact --source winget --silent --disable-interactivity
 Update-NeonPath
}
function Find-NeonPython {
 foreach($command in @('python','python3','py')){
  if(Get-Command $command -ErrorAction SilentlyContinue){
   $exe=& $command -c "import sys;print(sys.executable if (3,10)<=sys.version_info[:2]<=(3,12) else '')" 2>$null
   if($exe -and (Test-Path -LiteralPath $exe)){return $exe}
  }
 }
 $exe=Join-Path $env:LOCALAPPDATA 'Programs\Python\Python312\python.exe'
 if(Test-Path $exe){return $exe}
}
$py=Find-NeonPython
if(!$py){Install-NeonPrerequisite 'Python.Python.3.12'
 $py=Find-NeonPython}
if(!$py){throw 'Need Python 3.10-3.12. Try py -3.12 scripts/setup.py'}
if(!(Get-Command node.exe -ErrorAction SilentlyContinue) -or [version](& node.exe -p 'process.versions.node') -lt [version]'22.12.0'){Install-NeonPrerequisite 'OpenJS.NodeJS.LTS'}
if(!(Get-Command ffmpeg.exe -ErrorAction SilentlyContinue) -or !(Get-Command ffprobe.exe -ErrorAction SilentlyContinue)){Install-NeonPrerequisite 'Gyan.FFmpeg'}
$argsSetup=@((Join-Path $PSScriptRoot 'setup.py'))
if($Models){$argsSetup+='--models'}
& $py @argsSetup
if($LASTEXITCODE -ne 0){throw 'Makemotionvideo dependency setup incomplete. See command output.'}
