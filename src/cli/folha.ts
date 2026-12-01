import { existsSync, readFileSync } from "node:fs";
import path from "node:path";
import { renderStill, selectComposition } from "@remotion/renderer";
import { comBundle, RAIZ, SAIDA } from "../render-util";
import type { Canal } from "../tipos";

// Folha do elenco 2D para o dono aprovar: saida/folha-personagens.png
// Uso: npm run folha            (lê canal.json)
//      npm run folha -- outro.json
// No estilo 3D a folha sai do Blender: blender -b -P blender/folha_personagens.py

const arquivo = path.resolve(process.argv[2] ?? path.join(RAIZ, "canal.json"));
if (!existsSync(arquivo)) throw new Error(`Não achei ${arquivo}. Rode a configuração do canal primeiro.`);
const canal: Canal = JSON.parse(readFileSync(arquivo, "utf8"));

await comBundle(async (serveUrl) => {
  const inputProps = { canal };
  const composition = await selectComposition({ serveUrl, id: "FolhaPersonagens", inputProps });
  const saida = path.join(SAIDA, "folha-personagens.png");
  await renderStill({ composition, serveUrl, inputProps, output: saida });
  console.log("FOLHA_OK", saida);
});
