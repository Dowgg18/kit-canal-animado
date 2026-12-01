import { staticFile } from "remotion";
import type { Cenario } from "../tipos";
import { LINHA, escurecer } from "./Personagem2D";

// Cenários 2D em coordenadas do quadro (1080 x 1920). Os pés dos personagens ficam em y = PISO.
// Para um cenário novo do nicho (cozinha, academia, sala de aula...), copie uma base e troque as formas.

export const PISO = 1480;

type Cores = Record<"ceu" | "ceu2" | "chao" | "parede" | "detalhe", string>;

const PADRAO: Record<Exclude<Cenario["base"], "imagem">, Cores> = {
  liso: { ceu: "#8fd3ff", ceu2: "#e8f7ff", chao: "#9bd17a", parede: "#ffffff", detalhe: "#ffd23f" },
  quarto: { ceu: "#7cc4ff", ceu2: "#bfe4ff", chao: "#b9824f", parede: "#7a8fd6", detalhe: "#ff6b6b" },
  rua: { ceu: "#6ec3ff", ceu2: "#d8f0ff", chao: "#585c66", parede: "#e3b26b", detalhe: "#ffffff" },
  natureza: { ceu: "#5fb8ff", ceu2: "#d9f3ff", chao: "#6cc24a", parede: "#3f9a3a", detalhe: "#ffe066" },
  espaco: { ceu: "#05010f", ceu2: "#24104a", chao: "#8b8b99", parede: "#ff8c42", detalhe: "#ffffff" },
  estudio: { ceu: "#14121c", ceu2: "#2d2340", chao: "#1c1a24", parede: "#ff3d7f", detalhe: "#45d0ff" },
};

// Aleatório com semente: as estrelas e janelas ficam iguais em todo quadro.
function aleatorio(semente: number) {
  let s = semente;
  return () => ((s = (s * 1664525 + 1013904223) % 4294967296) / 4294967296);
}

export const Cenario2D: React.FC<{ cenario: Cenario; t: number }> = ({ cenario, t }) => {
  if (cenario.base === "imagem" && cenario.imagem) {
    return <image href={staticFile(cenario.imagem)} x={0} y={0} width={1080} height={1920} preserveAspectRatio="xMidYMid slice" />;
  }
  const base = cenario.base === "imagem" ? "liso" : cenario.base;
  const c: Cores = { ...PADRAO[base], ...cenario.cores };
  const s = { stroke: LINHA, strokeWidth: 6 };
  const ceu = (
    <>
      <defs>
        <linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={c.ceu} />
          <stop offset="1" stopColor={c.ceu2} />
        </linearGradient>
      </defs>
      <rect x={0} y={0} width={1080} height={1920} fill="url(#ceu)" />
    </>
  );

  switch (base) {
    case "liso":
      return (
        <>
          {ceu}
          <rect x={0} y={1330} width={1080} height={590} fill={c.chao} />
          <rect x={0} y={1330} width={1080} height={8} fill={escurecer(c.chao, 0.8)} />
        </>
      );
    case "quarto":
      return (
        <>
          <rect x={0} y={0} width={1080} height={1340} fill={c.parede} />
          {/* janela */}
          <rect x={640} y={470} width={300} height={360} rx={10} fill={c.ceu} {...s} />
          <line x1={790} x2={790} y1={470} y2={830} {...s} />
          <line x1={640} x2={940} y1={650} y2={650} {...s} />
          <circle cx={870} cy={540} r={34} fill="#fff6b0" />
          {/* pôster */}
          <rect x={120} y={520} width={200} height={270} rx={8} fill={c.detalhe} {...s} transform="rotate(-4 220 655)" />
          <circle cx={220} cy={630} r={46} fill="#fff" opacity={0.7} />
          {/* cama */}
          <rect x={-40} y={1150} width={420} height={210} rx={30} fill="#ffffff" {...s} />
          <rect x={-40} y={1230} width={420} height={130} rx={20} fill={c.detalhe} {...s} />
          {/* chão de taco */}
          <rect x={0} y={1340} width={1080} height={580} fill={c.chao} />
          {Array.from({ length: 6 }, (_, i) => (
            <line key={i} x1={0} x2={1080} y1={1400 + i * 90} y2={1400 + i * 90} stroke={escurecer(c.chao, 0.85)} strokeWidth={5} />
          ))}
          <rect x={0} y={1325} width={1080} height={22} fill={escurecer(c.parede, 0.7)} />
        </>
      );
    case "rua": {
      const r = aleatorio(7);
      const predios = [
        { x: -20, w: 260, h: 620 }, { x: 230, w: 220, h: 820 }, { x: 440, w: 240, h: 560 },
        { x: 670, w: 200, h: 900 }, { x: 860, w: 250, h: 680 },
      ];
      return (
        <>
          {ceu}
          {predios.map((p, i) => {
            const cor = escurecer(c.parede, 0.75 + (i % 3) * 0.12);
            return (
              <g key={i}>
                <rect x={p.x} y={1260 - p.h} width={p.w} height={p.h} fill={cor} {...s} />
                {Array.from({ length: Math.floor(p.h / 120) * 3 }, (_, j) => {
                  const col = j % 3;
                  const lin = Math.floor(j / 3);
                  return (
                    <rect key={j} x={p.x + 30 + col * ((p.w - 60) / 3)} y={1260 - p.h + 40 + lin * 120} width={(p.w - 100) / 3} height={70}
                      fill={r() > 0.6 ? "#ffe38a" : "#9fd0f5"} stroke={LINHA} strokeWidth={4} />
                  );
                })}
              </g>
            );
          })}
          <rect x={0} y={1250} width={1080} height={140} fill="#c9c9cf" {...s} />
          <rect x={0} y={1390} width={1080} height={530} fill={c.chao} />
          {Array.from({ length: 5 }, (_, i) => (
            <rect key={i} x={i * 240 + 40} y={1640} width={140} height={22} fill={c.detalhe} />
          ))}
        </>
      );
    }
    case "natureza":
      return (
        <>
          {ceu}
          <circle cx={830} cy={330} r={110} fill={c.detalhe} />
          {[[180, 420], [620, 260]].map(([x, y], i) => (
            <g key={i} fill="#fff" transform={`translate(${x + Math.sin(t * 0.3 + i) * 20} ${y})`}>
              <circle cx={0} cy={0} r={60} />
              <circle cx={70} cy={-20} r={75} />
              <circle cx={150} cy={0} r={55} />
            </g>
          ))}
          <ellipse cx={200} cy={1300} rx={520} ry={230} fill={escurecer(c.parede, 0.9)} />
          <ellipse cx={900} cy={1320} rx={480} ry={260} fill={c.parede} />
          <rect x={0} y={1290} width={1080} height={630} fill={c.chao} />
          <rect x={900} y={980} width={70} height={330} fill="#8b5a2b" {...s} />
          <circle cx={935} cy={930} r={150} fill={escurecer(c.parede, 1.1)} {...s} />
        </>
      );
    case "espaco": {
      const r = aleatorio(42);
      return (
        <>
          {ceu}
          {Array.from({ length: 160 }, (_, i) => {
            const x = r() * 1080;
            const y = r() * 1400;
            const brilho = 0.4 + 0.6 * Math.abs(Math.sin(t * 2 + i));
            return <circle key={i} cx={x} cy={y} r={1 + r() * 3} fill={c.detalhe} opacity={brilho} />;
          })}
          <circle cx={800} cy={480} r={150} fill={c.parede} {...s} />
          <ellipse cx={800} cy={480} rx={260} ry={50} fill="none" stroke={escurecer(c.parede, 1.25)} strokeWidth={14} transform="rotate(-15 800 480)" />
          <ellipse cx={540} cy={1700} rx={1000} ry={460} fill={c.chao} {...s} />
          {[[200, 1440, 60], [760, 1520, 90], [420, 1640, 45]].map(([x, y, rr], i) => (
            <ellipse key={i} cx={x} cy={y} rx={rr} ry={rr * 0.35} fill={escurecer(c.chao, 0.75)} />
          ))}
        </>
      );
    }
    case "estudio":
      return (
        <>
          {ceu}
          <defs>
            <radialGradient id="luz" cx="0.5" cy="0.45" r="0.5">
              <stop offset="0" stopColor={c.parede} stopOpacity={0.55} />
              <stop offset="1" stopColor={c.parede} stopOpacity={0} />
            </radialGradient>
          </defs>
          <circle cx={540} cy={860} r={620} fill="url(#luz)" />
          {[200, 880].map((x, i) => (
            <rect key={i} x={x - 18} y={300} width={36} height={1050} rx={18} fill={c.detalhe} opacity={0.35 + 0.25 * Math.sin(t * 3 + i)} />
          ))}
          <rect x={0} y={1350} width={1080} height={570} fill={c.chao} />
          <rect x={0} y={1350} width={1080} height={6} fill={c.detalhe} opacity={0.6} />
        </>
      );
  }
};
