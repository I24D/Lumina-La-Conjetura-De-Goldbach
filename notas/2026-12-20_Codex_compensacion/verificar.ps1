$ErrorActionPreference='Stop'
if (-not ('GoldbachAudit28' -as [type])) {
 Add-Type -ReferencedAssemblies System.Numerics -Path (Join-Path $PSScriptRoot 'Certificado.cs')
}
[GoldbachAudit28]::Run()
