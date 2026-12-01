import { existsSync } from "node:fs";
import path from "node:path";
import { renderStill, selectComposition } from "@remotion/renderer";
import { comBundle, ffmpeg, lerPlano, RAIZ, SAIDA } from "../render-util";

// Gera as duas thumbnails do episódio a partir do campo "thumb" do roteiro.
// Uso: npm run thumb -- public/ep/<id>/plano.json

const arquivo = process.argv[2];
if (!arquivo) throw new Error("Uso: npm run thumb -- public/ep/<id>/plano.json");
const plano = lerPlano(arquivo);

if (plano.estilo === "3d") {
  // Base da thumb 3D: um quadro da tomada escolhida, tirado do render do Blender.
  const cfg = plano.thumb ?? { tomada: plano.tomadas[0].id, linhas: [] };
  const video = path.join(SAIDA, "ep", plano.id, `tomada-${String(cfg.tomada).padStart(2, "0")}.mp4`);
  if (!existsSync(video)) throw new Error(`Falta renderizar a tomada ${cfg.tomada} para a thumb`);
  ffmpeg(["-ss", String(cfg.segundo ?? 0.5), "-i", video, "-frames:v", "1", "-q:v", "2", path.join(RAIZ, "public", "ep", plano.id, "thumb-base.jpg")]);
}

await comBundle(async (serveUrl) => {
  for (const formato of ["vertical", "horizontal"] as const) {
    const inputProps = { plano, formato };
    const composition = await selectComposition({ serveUrl, id: "Thumb", inputProps });
    const saida = path.join(SAIDA, `${plano.id}-thumb-${formato}.${formato === "vertical" ? "png" : "jpg"}`);
    await renderStill({ composition, serveUrl, inputProps, output: saida, ...(formato === "vertical" ? { imageFormat: "png" as const } : { imageFormat: "jpeg" as const, jpegQuality: 92 }) });
    console.log("  thumb:", saida);
  }
});
console.log("THUMB_OK");
