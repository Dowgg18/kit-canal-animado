import { cpSync, existsSync, rmSync } from "node:fs";
import path from "node:path";
import { renderMedia, selectComposition } from "@remotion/renderer";
import { comBundle, lerPlano, normalizarVolume, RAIZ, SAIDA } from "../render-util";

// Monta o MP4 final de um episódio.
// Uso: npm run montar -- public/ep/<id>/plano.json [--rascunho]
//   --rascunho: metade da resolução, para conferir ritmo e legenda rápido.

const arquivo = process.argv[2];
if (!arquivo) throw new Error("Uso: npm run montar -- public/ep/<id>/plano.json");
const rascunho = process.argv.includes("--rascunho");
const plano = lerPlano(arquivo);

if (plano.estilo === "3d") {
  // As tomadas do Blender ficam em saida/ep/<id>/; o Remotion só lê o que está em public/.
  for (const t of plano.tomadas) {
    // Os JPGs de cada quadro: ler o MP4 no Remotion perdia quadros ("No frame found at position").
    const nome = `tomada-${String(t.id).padStart(2, "0")}`;
    const origem = path.join(SAIDA, "ep", plano.id, nome);
    const ultimo = path.join(origem, `${String(t.quadros - 1).padStart(4, "0")}.jpg`);
    if (!existsSync(ultimo)) throw new Error(`Falta renderizar ${nome} (python scripts/renderizar_3d.py ${arquivo})`);
    cpSync(origem, path.join(RAIZ, "public", "ep", plano.id, nome), { recursive: true });
  }
}

const bruto = path.join(SAIDA, `${plano.id}-bruto.mp4`);
const final = path.join(SAIDA, rascunho ? `${plano.id}-rascunho.mp4` : `${plano.id}.mp4`);

await comBundle(async (serveUrl) => {
  const inputProps = { plano };
  const composition = await selectComposition({ serveUrl, id: "Episodio", inputProps });
  let ultimo = -1;
  await renderMedia({
    composition,
    serveUrl,
    codec: "h264",
    crf: 18,
    audioBitrate: "192k",
    outputLocation: bruto,
    inputProps,
    scale: rascunho ? 0.5 : 1,
    onProgress: ({ progress }) => {
      const pct = Math.floor(progress * 10) * 10;
      if (pct !== ultimo) console.log(`  montagem ${pct}%`), (ultimo = pct);
    },
  });
});

normalizarVolume(bruto, final);
rmSync(bruto);
console.log("EPISODIO_OK", final);
