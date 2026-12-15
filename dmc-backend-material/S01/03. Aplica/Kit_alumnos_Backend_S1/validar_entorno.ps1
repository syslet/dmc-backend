# Revisa las herramientas del curso Backend Aumentado (Windows PowerShell).
# Uso: powershell -ExecutionPolicy ByPass -File .\validar_entorno.ps1
$ok = $true
function Probar($nombre, $comando, $instalar) {
    try {
        $global:LASTEXITCODE = 0
        $lineas = @(& $comando 2>$null)
        $codigo = $LASTEXITCODE
        if ($codigo -ne 0 -or $lineas.Count -eq 0) { throw "codigo $codigo" }
        $salida = ($lineas | Where-Object { "$_".Trim() -ne "" } | Select-Object -First 1)
        Write-Host ("[OK]    {0}: {1}" -f $nombre, $salida)
    } catch {
        Write-Host ("[FALTA] {0}  ->  {1}" -f $nombre, $instalar) -ForegroundColor Red
        $script:ok = $false
    }
}
if (Get-Command winget -ErrorAction SilentlyContinue) {
    Write-Host ("[OK]    winget: {0}" -f (winget --version))
} else {
    Write-Host "[AVISO] winget no responde: instala App Installer desde Microsoft Store (solo hace falta para instalar Git con winget)." -ForegroundColor Yellow
}
Probar "git" { git --version } "winget install --id Git.Git -e --source winget"
Probar "uv"  { uv --version }  'powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"'
if (Get-Command uv -ErrorAction SilentlyContinue) {
    Probar "python (via uv)" { uv run --no-project python --version } "uv python install 3.12"
}
$claude = Get-Command claude -ErrorAction SilentlyContinue
$opencode = Get-Command opencode -ErrorAction SilentlyContinue
if ($claude)   { Probar "Claude Code" { claude --version } "irm https://claude.ai/install.ps1 | iex" }
if ($opencode) { Probar "OpenCode" { opencode --version } "npm install -g @opencode/cli" }
if (-not $claude -and -not $opencode) {
    Write-Host "[FALTA] Claude Code u OpenCode (necesitas al menos uno)  ->  irm https://claude.ai/install.ps1 | iex" -ForegroundColor Red
    $ok = $false
}
if ($ok) { Write-Host "`nTodo listo para la clase." -ForegroundColor Green }
else { Write-Host "`nInstala lo que falta, cierra y abre PowerShell, y vuelve a correr este script." -ForegroundColor Yellow }
