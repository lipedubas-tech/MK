@echo off
rem Abre a Katita 3D pronta para a defesa: Edge em modo app (sem abas nem barra de
rem endereco), direto na aba "2. A cirurgia". Funciona tambem do pendrive, desde que
rem a pasta katita-3d esteja no mesmo lugar em relacao a esta (estagio\defesa\apresentacao-nova).
rem
rem Na defesa: arraste a janela para a tela do projetor (Win+Shift+seta), aperte F para
rem tela cheia e deixe parada na etapa 2. Troque com o Canva por Alt+Tab.

set "K=%~dp0..\..\..\katita-3d\dist\katita-offline.html"
for %%I in ("%K%") do set "K=%%~fI"
if not exist "%K%" (
  echo Nao achei a Katita 3D em: %K%
  pause
  exit /b 1
)
set "U=%K:\=/%"
set "U=%U: =%%20%"
start "" msedge --app="file:///%U%#cirurgia" --start-maximized
