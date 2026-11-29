// Grava os trechos das animações em vídeo (mp4) para entrar nos slides.
//
// Uso (precisa do playwright e do ffmpeg-static instalados em algum node_modules):
//   NODE_PATH=<pasta>/node_modules node estagio/defesa/apresentacao-nova/gravar-videos.cjs [nome...]
// Sem nome, grava todos. Saída: videos/<nome>.mp4 e videos/<nome>.jpg (a imagem de capa).
//
// Os trechos seguem estagio/defesa/tempo-animacoes.md. A Katita fica ao vivo na defesa
// (Alt+Tab); o vídeo dela é só o plano B.
const path = require("path");
const fs = require("fs");
const { execFileSync } = require("child_process");
const { chromium } = require("playwright");
const ffmpeg = require("ffmpeg-static");

const AQUI = __dirname;
const REPO = path.resolve(AQUI, "..", "..", "..");
const SAIDA = path.join(AQUI, "videos");
const TMP = path.join(require("os").tmpdir(), "gravar-videos");

// Cada passo: { tecla } aperta uma tecla; { espera } segura a cena (segundos).
const TRECHOS = {
  quimio: {
    arquivo: "estagio/quimioterapia/dist/quimio-offline.html",
    hash: "#c1",
    largura: 1600, altura: 900,
    antes: 7.5,            // espera o aviso de teclas sumir (6 s) antes de começar
    inicio: [{ tecla: "Home" }],
    passos: [
      { espera: 7 },                       // cena 1: a seringa enchendo de vermelho
      { tecla: "ArrowRight" }, { espera: 7 },
      { tecla: "4" }, { espera: 7 },       // cena 4: por que 21 dias
      { tecla: "ArrowRight" }, { espera: 7 },
      { tecla: "ArrowRight" }, { espera: 9 },
    ],
  },
};

async function gravar(nome, t) {
  fs.mkdirSync(TMP, { recursive: true });
  fs.mkdirSync(SAIDA, { recursive: true });
  const pasta = fs.mkdtempSync(path.join(TMP, nome + "-"));
  const browser = await chromium.launch({ channel: "chrome", headless: true,
    args: ["--autoplay-policy=no-user-gesture-required"] });
  const context = await browser.newContext({ viewport: { width: t.largura, height: t.altura } });
  const page = await context.newPage();
  const url = "file:///" + path.join(REPO, t.arquivo).replace(/\\/g, "/") + (t.hash || "");
  await page.goto(url);
  await page.waitForTimeout(t.antes * 1000);

  // Captura os quadros direto do Chrome (CDP screencast): cada quadro chega com a hora
  // em que foi desenhado, e o ffmpeg monta o vídeo respeitando esses intervalos.
  const cdp = await context.newCDPSession(page);
  const quadros = [];
  let gravando = false;
  cdp.on("Page.screencastFrame", async ({ data, metadata, sessionId }) => {
    if (gravando) quadros.push({ t: metadata.timestamp, data });
    try { await cdp.send("Page.screencastFrameAck", { sessionId }); } catch (e) { /* fim */ }
  });
  await cdp.send("Page.startScreencast", { format: "jpeg", quality: 88,
    maxWidth: t.largura, maxHeight: t.altura, everyNthFrame: 1 });
  gravando = true;
  for (const p of t.inicio || []) if (p.tecla) await page.keyboard.press(p.tecla);
  for (const p of t.passos) {
    if (p.tecla) await page.keyboard.press(p.tecla);
    if (p.espera) await page.waitForTimeout(p.espera * 1000);
  }
  const fim = Date.now() / 1000;
  gravando = false;
  await cdp.send("Page.stopScreencast");
  await browser.close();
  if (!quadros.length) throw new Error("nenhum quadro capturado");

  // Lista de quadros com a duração de cada um, para o ffmpeg (concat demuxer).
  const linhas = ["ffconcat version 1.0"];
  quadros.forEach((q, i) => {
    const arq = path.join(pasta, String(i).padStart(5, "0") + ".jpg");
    fs.writeFileSync(arq, Buffer.from(q.data, "base64"));
    const prox = i + 1 < quadros.length ? quadros[i + 1].t : fim;
    linhas.push(`file '${arq.replace(/\\/g, "/")}'`, `duration ${Math.max(prox - q.t, 0.001).toFixed(4)}`);
  });
  linhas.push(`file '${path.join(pasta, String(quadros.length - 1).padStart(5, "0") + ".jpg").replace(/\\/g, "/")}'`);
  const lista = path.join(pasta, "lista.txt");
  fs.writeFileSync(lista, linhas.join("\n"));

  const mp4 = path.join(SAIDA, nome + ".mp4");
  const jpg = path.join(SAIDA, nome + ".jpg");
  execFileSync(ffmpeg, ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
    "-vf", `scale=${t.largura}:${t.altura}:force_original_aspect_ratio=decrease,pad=${t.largura}:${t.altura}:(ow-iw)/2:(oh-ih)/2,fps=30`,
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "medium", "-crf", "22",
    "-movflags", "+faststart", "-an", mp4]);
  execFileSync(ffmpeg, ["-y", "-loglevel", "error", "-ss", "3", "-i", mp4, "-frames:v", "1", "-q:v", "3", jpg]);
  fs.rmSync(pasta, { recursive: true, force: true });
  const mb = (fs.statSync(mp4).size / 1e6).toFixed(1);
  const dur = (fim - quadros[0].t).toFixed(1);
  console.log(`${nome}: ${mp4} (${mb} MB, ${dur} s, ${quadros.length} quadros)`);
}

(async () => {
  const nomes = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(TRECHOS);
  for (const n of nomes) {
    if (!TRECHOS[n]) { console.error("trecho desconhecido:", n); process.exitCode = 1; continue; }
    await gravar(n, TRECHOS[n]);
  }
})();
