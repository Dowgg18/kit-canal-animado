import { loadFont } from "@remotion/google-fonts/Poppins";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import type { Fala, Objeto } from "./tipos";

export const { fontFamily } = loadFont("normal", { weights: ["800"], subsets: ["latin", "latin-ext"] });
export const contorno = { WebkitTextStroke: "14px #000", paintOrder: "stroke fill", textShadow: "0 8px 22px rgba(0,0,0,0.65)" } as const;

// Zonas seguras do Shorts/TikTok/Reels em 1080 x 1920:
//  - topo até ~290 px fica embaixo da interface; título e rótulo começam em 290;
//  - a coluna de curtir/comentar cobre x > 888; o texto fica entre x 120 e 888;
//  - a legenda vai em y 1100–1248; abaixo disso vêm a descrição e os botões.

function grafias(fala: Fala) {
  const tokens = fala.texto.split(/\s+/).filter(Boolean);
  return tokens.length === fala.palavras.length ? tokens : fala.palavras.map((w) => w.p);
}

// Blocos de até 3 palavras e ~15 letras, quebrando em pontuação ou pausa.
export function blocos(fala: Fala) {
  const g = grafias(fala);
  const out: { palavras: Fala["palavras"]; textos: string[] }[] = [];
  let atual: Fala["palavras"] = [];
  let textos: string[] = [];
  fala.palavras.forEach((w, i) => {
    atual.push(w);
    textos.push(g[i]);
    const prox = fala.palavras[i + 1];
    const letras = textos.reduce((n, x) => n + x.length + 1, 0);
    if (!prox || atual.length === 3 || /[.,!?:;]$/.test(g[i]) || prox.ini - w.fim > 0.3 || letras + (g[i + 1]?.length ?? 0) > 15) {
      out.push({ palavras: atual, textos });
      atual = [];
      textos = [];
    }
  });
  return out;
}

export const Legenda: React.FC<{ fala: Fala; ate: number; cor: string }> = ({ fala, ate, cor }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const grupo = blocos(fala).findLast((b) => b.palavras[0].ini <= t + 0.04);
  if (!grupo || t >= ate || t > grupo.palavras[grupo.palavras.length - 1].fim + 0.5) return null;
  const pop = spring({ frame: frame - Math.round(grupo.palavras[0].ini * fps), fps, config: { damping: 12, stiffness: 240 } });
  return (
    <AbsoluteFill style={{ top: 1100, alignItems: "center", paddingLeft: 120, paddingRight: 192 }}>
      <div style={{ transform: `scale(${0.82 + 0.18 * pop})`, display: "flex", flexWrap: "wrap", justifyContent: "center", gap: "0 20px", fontFamily, fontWeight: 800, fontSize: 74, lineHeight: 1.1, textTransform: "uppercase", textAlign: "center" }}>
        {grupo.palavras.map((w, i) => (
          <span key={i} style={{ ...contorno, color: t >= w.ini && t <= w.fim + 0.06 ? cor : "#ffffff" }}>
            {grupo.textos[i].replace(/[.,;:]+$/, "")}
          </span>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// Título grande do primeiro quadro (o gancho). Já nasce inteiro no quadro 0: é o que aparece na prévia do feed.
export const Titulo: React.FC<{ texto: string; cor: string }> = ({ texto, cor }) => {
  const frame = useCurrentFrame();
  const tremor = frame < 8 ? Math.sin(frame * 3) * (8 - frame) * 1.5 : 0;
  const maior = Math.max(...texto.split(/\s+/).map((p) => p.length));
  const tamanho = Math.min(96, Math.floor(768 / (maior * 0.7)));
  return (
    <AbsoluteFill style={{ top: 290, alignItems: "center", paddingLeft: 120, paddingRight: 192 }}>
      <div style={{ transform: `translateX(${tremor}px)`, maxWidth: 768, fontFamily, fontWeight: 800, fontSize: tamanho, lineHeight: 1.05, textAlign: "center", textWrap: "balance", textTransform: "uppercase", color: cor, ...contorno } as React.CSSProperties}>
        {texto}
      </div>
    </AbsoluteFill>
  );
};

// Rótulo amarelo do topo: o degrau da escada ("DIA 1", "1 ANO DEPOIS", "ERRO Nº 3").
export const Rotulo: React.FC<{ texto: string; cor: string }> = ({ texto, cor }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 9, stiffness: 200, overshootClamping: true } });
  return (
    <AbsoluteFill style={{ top: 300, alignItems: "center", paddingLeft: 120, paddingRight: 192 }}>
      <div style={{ transform: `scale(${pop}) rotate(${(1 - pop) * -8}deg)`, fontFamily, fontWeight: 800, fontSize: 82, lineHeight: 1.05, textAlign: "center", textTransform: "uppercase", color: cor, ...contorno }}>
        {texto}
      </div>
    </AbsoluteFill>
  );
};

// Emoji, texto ou imagem por cima da cena, com uma animação de entrada.
export const ObjetoNaTela: React.FC<{ objeto: Objeto; yPadrao?: number; imagem?: (src: string) => string }> = ({ objeto: o, yPadrao = 480, imagem }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps - (o.entra ?? 0);
  if (t < 0) return null;
  const x = o.x ?? 540;
  const y = o.y ?? yPadrao; // sem y: o lugar livre do plano (ver Y_OBJETO em Episodio.tsx)
  const tam = o.tamanho ?? 260;
  const q = Math.round(t * fps);
  let transform = "";
  switch (o.anim ?? "pop") {
    case "pop":
      transform = `scale(${spring({ frame: q, fps, config: { damping: 8, stiffness: 180 } })})`;
      break;
    case "cai": {
      const k = spring({ frame: q, fps, config: { damping: 7, stiffness: 120 } });
      transform = `translateY(${(1 - k) * -(y + tam)}px)`;
      break;
    }
    case "treme":
      transform = `rotate(${Math.sin(t * 40) * 10}deg) scale(${Math.min(1, t * 8)})`;
      break;
    case "cresce":
      transform = `scale(${interpolate(t, [0, 1.2], [0.2, 1.3], { extrapolateRight: "clamp" })})`;
      break;
    case "voa":
      transform = `translate(${t * 900}px, ${-t * 700}px) rotate(${t * 360}deg)`;
      break;
  }
  const conteudo =
    o.tipo === "imagem" && imagem ? (
      <img src={imagem(o.valor)} style={{ width: tam, height: tam, objectFit: "contain" }} />
    ) : o.tipo === "texto" ? (
      <div style={{ fontFamily, fontWeight: 800, fontSize: tam * 0.4, color: o.cor ?? "#fff", textAlign: "center", textTransform: "uppercase", whiteSpace: "nowrap", ...contorno }}>{o.valor}</div>
    ) : (
      <div style={{ fontSize: tam, lineHeight: 1, filter: "drop-shadow(0 10px 18px rgba(0,0,0,.45))" }}>{o.valor}</div>
    );
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: "translate(-50%, -50%)" }}>
      <div style={{ transform }}>{conteudo}</div>
    </div>
  );
};
