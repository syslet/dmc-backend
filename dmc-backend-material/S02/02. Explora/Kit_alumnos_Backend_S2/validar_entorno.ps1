# Revisa las herramientas de la sesión 1 de Backend Aumentado.
$ok = $true
function Probar($nombre, $comando) {
    try {
        $salida = & $comando 2>&1 | Select-Object -First 1
        Write-Host ("[OK]    {0}: {1}" -f $nombre, $salida)
    } catch {
        Write-Host ("[FALTA] {0}" -f $nombre) -ForegroundColor Red
        $script:ok = $false
    }
}
Probar "git"    { git --version }
Probar "uv"     { uv --version }
Probar "python" { uv run --no-project python --version }
$claude = Get-Command claude -ErrorAction SilentlyContinue
$opencode = Get-Command opencode -ErrorAction SilentlyContinue
if ($claude)   { Probar "Claude Code" { claude --version } }
if ($opencode) { Probar "OpenCode" { opencode --version } }
if (-not $claude -and -not $opencode) {
    Write-Host "[FALTA] Claude Code u OpenCode (necesitas al menos uno)" -ForegroundColor Red
    $ok = $false
}
if ($ok) { Write-Host "`nTodo listo para la sesión 1." -ForegroundColor Green }
else { Write-Host "`nInstala lo que falta y vuelve a correr este script." -ForegroundColor Yellow }
