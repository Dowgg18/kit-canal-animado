import { AbsoluteFill, Img, staticFile } from "remotion";
import { Cena2D } from "./2d/Cena2D";
import { contorno, fontFamily } from "./Textos";
import type { Plano } from "./tipos";

// Thumbnail: um quadro forte do episódio + 2 ou 3 linhas curtas, uma delas em vermelho.
// Vertical 1080 x 1920 (Shorts/TikTok/Reels) e horizontal 1280 x 720 (YouTube).

export type ThumbProps = { plano: Plano; formato: "vertical" | "horizontal" };

export const Thumb: React.FC<ThumbProps> = ({ plano, formato }) => {
  const cfg = plano.thumb ?? { tomada: plano.tomadas[0]?.id ?? 1, linhas: [plano.titulo] };
  const tomada = plano.tomadas.find((t) => t.id === cfg.tomada) ?? plano.tomadas[0];
  const cores = { titulo: "#ffd23f", destaque: "#ff3b3b", ...plano.canal.cores };
  const horizontal = formato === "horizontal";
  const escala = horizontal ? 1280 / 1080 : 1;

  const cena =
    plano.estilo === "3d" ? (
      <Img src={staticFile(`ep/${plano.id}/thumb-base.jpg`)} style={{ width: 1080, height: 1920 }} />
    ) : tomada ? (
      <Cena2D tomada={tomada} canal={plano.canal} t={cfg.segundo ?? 1} fps={plano.fps} />
    ) : null;

  const linhas = cfg.linhas;
  const tamanho = horizontal ? 104 : 120;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000", overflow: "hidden" }}>
      <div style={{ position: "absolute", width: 1080, height: 1920, transformOrigin: "0 0", transform: horizontal ? `translate(0px, ${360 - 820 * escala}px) scale(${escala})` : undefined }}>
        {cena}
      </div>
      <AbsoluteFill
        style={{
          justifyContent: horizontal ? "center" : "flex-start",
          alignItems: horizontal ? "flex-start" : "center",
          padding: horizontal ? "0 0 0 60px" : "300px 120px 0 120px",
          background: horizontal ? "linear-gradient(90deg, rgba(0,0,0,.55), rgba(0,0,0,0) 60%)" : undefined,
        }}
      >
        <div style={{ maxWidth: horizontal ? 700 : 840, fontFamily, fontWeight: 800, fontSize: tamanho, lineHeight: 1.0, textAlign: horizontal ? "left" : "center", textTransform: "uppercase" }}>
          {linhas.map((l, i) => (
            <div key={i} style={{ ...contorno, WebkitTextStroke: "18px #000", color: cfg.destaque?.includes(i) ? cores.destaque : cores.titulo }}>
              {l}
            </div>
          ))}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
