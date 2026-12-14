#!/usr/bin/env bash
# Monta a pasta DEFESA-15-12 (ver pendrive.md) no destino dado.
# Uso: bash estagio/defesa/ensaio/montar-pendrive.sh /caminho/do/pendrive
# Rodar da raiz do repositório. Precisa de internet só para o git fetch.
set -euo pipefail
DEST="${1:?informe o destino, ex.: /media/pendrive}"
P="$DEST/DEFESA-15-12"
VID=ccr-562c3a17-x6igoi   # branch do PR #127 (vídeos do plano B)
GAT=ccr-9b02f983-ymo8zk   # branch do PR #129 (vídeo do Gatito)

git fetch -q origin "$VID" "$GAT" || echo "aviso: git fetch falhou; usando o que já existe localmente"
mkdir -p "$P/1-animacoes" "$P/2-videos" "$P/3-folhas"

cp katita-3d/dist/katita-offline.html            "$P/1-animacoes/"
cp castracao-osh/osh-3d.html                     "$P/1-animacoes/"
cp estagio/animacao-nodulectomia/index.html      "$P/1-animacoes/nodulectomia.html"

for v in katita-3d castracao-3d nodulectomia-3d; do
  git show "origin/$VID:estagio/defesa/plano-b/videos/$v.mp4" > "$P/2-videos/$v.mp4"
done
git show "origin/$GAT:estagio/defesa/homenagem-gatito/video-gatito-recorte.mp4" > "$P/2-videos/gatito.mp4"

for f in respostas-de-emergencia respostas-de-emergencia-verso se-o-link-nao-abrir folha-cronometro-dia15 folha-cronometro-dia15-sem-ensaio; do
  cp "estagio/defesa/ensaio/$f.pdf" "$P/3-folhas/"
done

find "$P" -type f | sort | while read -r f; do du -h "$f"; done
echo "Pronto. Falta só pôr na raiz o PDF e o PPTX da v3 baixados do Canva."
