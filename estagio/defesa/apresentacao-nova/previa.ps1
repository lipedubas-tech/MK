# Monta a apresentação nova e gera as prévias pelo próprio PowerPoint.
#
# Uso (PowerShell):  .\estagio\defesa\apresentacao-nova\previa.ps1
#        sem abrir:  .\estagio\defesa\apresentacao-nova\previa.ps1 -NaoAbrir
#
# 1. Fecha o .pptx no PowerPoint, se estiver aberto (senão o arquivo fica travado).
# 2. Roda montar.py.
# 3. Exporta cada slide em PNG para previas/ e junta tudo em previas/folha.jpg.
# 4. Reabre o .pptx no PowerPoint para o Felipe ver.
param([switch]$NaoAbrir)
$ErrorActionPreference = "Stop"

$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$pptx = Join-Path $aqui "Defesa-de-Estagio-Felipe-v2.pptx"
$previas = Join-Path $aqui "previas"

$py = "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"
if (-not (Test-Path $py)) { $py = (Get-Command python -ErrorAction Stop).Source }

$app = New-Object -ComObject PowerPoint.Application
foreach ($p in @($app.Presentations)) {
    if ($p.FullName -eq $pptx) { $p.Close() }
}

& $py -W ignore (Join-Path $aqui "montar.py")
if ($LASTEXITCODE -ne 0) { throw "montar.py falhou" }

New-Item -ItemType Directory -Force $previas | Out-Null
Get-ChildItem $previas -Filter "slide-*.png" | Remove-Item
# Abre sem janela, só para exportar (somente leitura, sem título, sem janela).
# Logo depois de fechar o arquivo, o PowerPoint às vezes recusa abrir (0x80048240):
# tenta de novo algumas vezes.
$pres = $null
for ($t = 1; $t -le 6 -and -not $pres; $t++) {
    try { $pres = $app.Presentations.Open($pptx, -1, 0, 0) }
    catch { Start-Sleep -Seconds 2 }
}
if (-not $pres) { throw "o PowerPoint não abriu o arquivo para exportar as prévias" }
$n = $pres.Slides.Count
for ($i = 1; $i -le $n; $i++) {
    $arq = Join-Path $previas ("slide-{0:D2}.png" -f $i)
    $pres.Slides.Item($i).Export($arq, "PNG", 1600, 1200)
}
$pres.Close()
Write-Output "prévias: $n slides em $previas"

& $py -W ignore (Join-Path $aqui "folha.py")

if (-not $NaoAbrir) {
    $app.Visible = -1
    $app.Presentations.Open($pptx) | Out-Null
}
