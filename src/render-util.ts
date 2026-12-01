import { spawnSync } from "node:child_process";
import { mkdirSync, readFileSync, rmSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { bundle } from "@remotion/bundler";
import type { Plano } from "./tipos";

export const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
export const SAIDA = path.join(RAIZ, "saida");
mkdirSync(SAIDA, { recursive: true });

export const lerPlano = (arquivo: string): Plano => JSON.parse(readFileSync(path.resolve(arquivo), "utf8"));

// Empacota o projeto Remotion; o pacote vai para a pasta temporária e é apagado no fim.
export async function comBundle<T>(fn: (serveUrl: string) => Promise<T>): Promise<T> {
  const serveUrl = await bundle({ entryPoint: path.join(RAIZ, "src", "index.ts"), publicDir: path.join(RAIZ, "public") });
  try {
    return await fn(serveUrl);
  } finally {
    rmSync(serveUrl, { recursive: true, force: true });
  }
}

export function ffmpeg(args: string[]) {
  const r = spawnSync("ffmpeg", ["-v", "error", "-y", ...args], { encoding: "utf8" });
  if (r.status !== 0) throw new Error(`ffmpeg falhou: ${r.stderr}`);
  return r;
}

// Volume de short: -14 LUFS, pico -1,5 dBTP, em duas passadas do loudnorm (o vídeo é copiado sem recodificar).
export function normalizarVolume(entrada: string, saida: string) {
  const alvo = "I=-14:TP=-1.5:LRA=11";
  const medida = spawnSync("ffmpeg", ["-hide_banner", "-i", entrada, "-af", `loudnorm=${alvo}:print_format=json`, "-f", "null", "-"], { encoding: "utf8" });
  const ini = medida.stderr.lastIndexOf("{");
  const m = JSON.parse(medida.stderr.slice(ini, medida.stderr.indexOf("}", ini) + 1));
  const filtro = `loudnorm=${alvo}:measured_I=${m.input_i}:measured_TP=${m.input_tp}:measured_LRA=${m.input_lra}:measured_thresh=${m.input_thresh}:offset=${m.target_offset}:linear=true`;
  ffmpeg(["-i", entrada, "-af", filtro, "-ar", "48000", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", saida]);
  console.log(`  volume: ${m.input_i} LUFS -> -14 LUFS`);
}
