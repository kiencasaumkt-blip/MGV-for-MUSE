# Optional Windows installer. The agent can also call the same setup script directly.
$ErrorActionPreference='Stop'
& (Join-Path $PSScriptRoot '.agents\skills\motion-video-8-1\scripts\setup.ps1') -GlobalSkill -Tools -Models
