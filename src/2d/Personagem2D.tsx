import { useId } from "react";
import type { Acao, Expressao, Visual } from "../tipos";

// Personagem cartoon em SVG, montado a partir do "visual" do canal.json.
// Coordenadas locais: 400 x 825, pés em y = 825, centro em x = 200. Quem posiciona é a Cena2D.
// Para criar um visual novo (chapéu, rabo, asas...), acrescente um caso aqui: é só SVG.

export const LINHA = "#1d1b22";
export const PES_LOCAL = 825;
export const CABECA_LOCAL = { x: 200, y: 230 };

export function escurecer(hex: string, f = 0.8) {
  const n = parseInt(hex.replace("#", ""), 16);
  const c = (v: number) => Math.max(0, Math.min(255, Math.round(v * f)));
  return `rgb(${c((n >> 16) & 255)},${c((n >> 8) & 255)},${c(n & 255)})`;
}

export type Pose = {
  bE: number; // braço esquerdo (graus, + = para fora/para cima)
  bD: number; // braço direito
  pE: number; // perna esquerda
  pD: number;
  bob: number; // sobe/desce do corpo (px)
  incl: number; // inclinação do corpo (graus)
  tremor: number; // px
  olharX: number; // -1..1
  olharY: number;
  cabeca: number; // inclinação da cabeça (graus)
};

// Tudo depende só do tempo: o mesmo quadro sempre sai igual (o Remotion renderiza fora de ordem).
export function calcularPose(acao: Acao, t: number, boca: number): Pose {
  const p: Pose = {
    bE: 8 + Math.sin(t * 1.3) * 2, bD: 8 + Math.sin(t * 1.3 + 1) * 2, pE: 0, pD: 0,
    bob: Math.sin(t * 2.4) * 3, incl: 0, tremor: 0,
    olharX: Math.sin(t * 0.5) * 0.25, olharY: 0, cabeca: Math.sin(t * 0.8) * 2,
  };
  switch (acao) {
    case "falar":
      p.bE = 14 + Math.sin(t * 3.1) * 8;
      p.bD = 30 + Math.sin(t * 4.3) * 16 + boca * 12;
      p.cabeca = Math.sin(t * 2.6) * 4;
      break;
    case "apontar":
      p.bD = 95 + Math.sin(t * 2) * 3;
      p.olharX = 0.8;
      break;
    case "comemorar":
      p.bE = 155 + Math.sin(t * 12) * 12;
      p.bD = 155 + Math.sin(t * 12 + 1.5) * 12;
      p.bob = -Math.abs(Math.sin(t * 6)) * 30;
      break;
    case "susto":
      p.bE = 125;
      p.bD = 125;
      p.tremor = Math.sin(t * 50) * 4;
      p.bob = -8;
      break;
    case "pensar": // mão coçando a cabeça, olhar para cima
      p.bD = 160;
      p.bE = -25;
      p.olharX = 0.5;
      p.olharY = -0.7;
      p.cabeca = 6;
      break;
    case "tchau":
      p.bD = 150 + Math.sin(t * 10) * 18;
      break;
    case "bracos_cruzados":
      p.bE = -38;
      p.bD = -38;
      break;
    case "andar": {
      const c = Math.sin(t * 7);
      Object.assign(p, { bE: 8 + c * 22, bD: 8 - c * 22, pE: c * 20, pD: -c * 20, bob: -Math.abs(c) * 8 });
      break;
    }
    case "correr": {
      const c = Math.sin(t * 13);
      Object.assign(p, { bE: 20 + c * 45, bD: 20 - c * 45, pE: c * 35, pD: -c * 35, bob: -Math.abs(c) * 18, incl: 8 });
      break;
    }
  }
  return p;
}

const piscar = (t: number, semente: number) => {
  const ciclo = (t + semente + 0.9) % 3.4; // nunca pisca no primeiro quadro
  return ciclo < 0.14 ? Math.sin((ciclo / 0.14) * Math.PI) : 0;
};

type Props = {
  visual: Visual;
  acao: Acao;
  expressao: Expressao;
  boca: number; // 0..1, abertura vinda do áudio
  t: number; // segundos desde o início da tomada
  olharX?: number; // sobrescreve o olhar da pose
  semente?: number;
};

export const Personagem2D: React.FC<Props> = ({ visual: v, acao, expressao, boca, t, olharX, semente = 0 }) => {
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const pose = calcularPose(acao, t, boca);
  const ox = olharX ?? pose.olharX;
  const oy = pose.olharY;
  const pele = v.pele;
  const sombraPele = escurecer(pele, 0.82);
  const sapato = v.sapato ?? "#2a2a2e";
  const corpo = v.corpo ?? "feijao";
  const s = { stroke: LINHA, strokeWidth: 6, strokeLinejoin: "round" as const };

  // Olhos e pálpebras por expressão
  const susto = expressao === "susto";
  const olhoRx = susto ? 46 : 40;
  const olhoRy = susto ? 54 : 46;
  const palpebraBase = expressao === "desconfiado" ? 0.45 : expressao === "feliz" ? 0.2 : expressao === "triste" ? 0.3 : expressao === "bravo" ? 0.25 : 0.08;
  const palpebra = Math.min(1, palpebraBase + piscar(t, semente) * (1 - palpebraBase));
  const sobr: Record<Expressao, [number, number, number, number]> = {
    // [rotação esq, rotação dir, y esq, y dir]
    neutro: [0, 0, -68, -68],
    feliz: [-6, 6, -74, -74],
    susto: [-4, 4, -88, -88],
    bravo: [20, -20, -60, -60],
    triste: [-16, 16, -70, -70],
    desconfiado: [8, -12, -60, -80],
    apaixonado: [-8, 8, -76, -76],
  };
  const [rE, rD, yE, yD] = sobr[expressao];

  // Boca: aberta (D) quando fala ou em susto; fechada conforme a expressão.
  const abertura = Math.max(boca, susto ? 0.55 : 0);
  const bocaAberta = abertura > 0.06;
  const fundo = 6 + abertura * 52;

  const olho = (cx: number, lado: number) => (
    <g key={lado}>
      <clipPath id={`${id}o${lado}`}>
        <ellipse cx={cx} cy={-5} rx={olhoRx} ry={olhoRy} />
      </clipPath>
      <ellipse cx={cx} cy={-5} rx={olhoRx} ry={olhoRy} fill="#fff" {...s} />
      <g clipPath={`url(#${id}o${lado})`}>
        {expressao === "apaixonado" ? (
          <path
            transform={`translate(${cx + ox * 12} ${-5 + oy * 12}) scale(1.6)`}
            d="M0 8 C-14 -2 -12 -14 -4 -12 C-1 -11 0 -8 0 -6 C0 -8 1 -11 4 -12 C12 -14 14 -2 0 8 Z"
            fill="#e8304f"
          />
        ) : (
          <>
            <circle cx={cx + ox * 14} cy={-5 + oy * 14} r={susto ? 15 : 20} fill={v.olhos ?? "#5b3a1e"} />
            <circle cx={cx + ox * 14} cy={-5 + oy * 14} r={susto ? 8 : 10} fill="#111" />
            <circle cx={cx + ox * 14 + 6} cy={-5 + oy * 14 - 7} r={5} fill="#fff" />
          </>
        )}
        {/* pálpebra de cima: cor de pele descendo sobre o olho */}
        <rect x={cx - 60} y={-5 - olhoRy - 2} width={120} height={palpebra * olhoRy * 2 + 2} fill={pele} />
      </g>
      {palpebra > 0.05 && <line x1={cx - olhoRx + 4} x2={cx + olhoRx - 4} y1={-5 - olhoRy + palpebra * olhoRy * 2} y2={-5 - olhoRy + palpebra * olhoRy * 2} stroke={LINHA} strokeWidth={5} strokeLinecap="round" />}
      <ellipse cx={cx} cy={-5} rx={olhoRx} ry={olhoRy} fill="none" {...s} />
    </g>
  );

  const cabeloAtras = () => {
    if (v.estilo_cabelo === "longo") return <rect x={-165} y={-70} width={330} height={270} rx={80} fill={v.cabelo} {...s} />;
    if (v.estilo_cabelo === "coque") return <circle cx={0} cy={-150} r={58} fill={v.cabelo} {...s} />;
    return null;
  };
  const capa = "M -152 -5 C -165 -125 -80 -168 0 -168 C 80 -168 165 -125 152 -5 C 125 -62 62 -88 0 -88 C -62 -88 -125 -62 -152 -5 Z";
  const cabeloFrente = () => {
    switch (v.estilo_cabelo) {
      case "careca":
        return <ellipse cx={-50} cy={-105} rx={36} ry={16} fill="#fff" opacity={0.35} transform="rotate(-20 -50 -105)" />;
      case "curto":
      case "longo":
      case "coque":
        return <path d={capa} fill={v.cabelo} {...s} />;
      case "topete":
        return (
          <>
            <path d={capa} fill={v.cabelo} {...s} />
            <ellipse cx={30} cy={-150} rx={88} ry={50} fill={v.cabelo} transform="rotate(-14 30 -150)" {...s} />
          </>
        );
      case "cacheado":
        return (
          <>
            <path d={capa} fill={v.cabelo} {...s} />
            {Array.from({ length: 11 }, (_, i) => {
              const a = Math.PI + (i / 10) * Math.PI;
              return <circle key={i} cx={Math.cos(a) * 140} cy={Math.sin(a) * 118 - 20} r={40} fill={v.cabelo} {...s} />;
            })}
          </>
        );
      case "bone":
        return (
          <>
            <path d="M -150 -38 C -155 -150 155 -150 150 -38 Z" fill={v.roupa} {...s} />
            <path d="M 0 -42 L 175 -42 C 190 -42 190 -22 175 -20 L 0 -24 Z" fill={escurecer(v.roupa, 0.8)} {...s} />
          </>
        );
    }
  };

  const acessorio = v.acessorio ?? "nenhum";
  const temOculos = acessorio === "oculos" || acessorio === "oculos_barba";
  const temBarba = acessorio === "barba" || acessorio === "oculos_barba";

  const tronco =
    corpo === "pera" ? (
      <path d="M 140 362 Q 200 345 260 362 Q 318 520 306 632 Q 200 668 94 632 Q 82 520 140 362 Z" fill={v.roupa} {...s} />
    ) : (
      <rect x={corpo === "quadrado" ? 100 : 106} y={360} width={corpo === "quadrado" ? 200 : 188} height={280} rx={corpo === "quadrado" ? 36 : 84} fill={v.roupa} {...s} />
    );

  const braco = (lado: "E" | "D") => {
    const ang = lado === "E" ? pose.bE : -pose.bD;
    const x = lado === "E" ? 124 : 276;
    return (
      <g transform={`translate(${x} 410) rotate(${ang})`}>
        <rect x={-22} y={-10} width={44} height={190} rx={22} fill={v.roupa} {...s} />
        <circle cx={0} cy={192} r={30} fill={pele} {...s} />
      </g>
    );
  };
  const perna = (lado: "E" | "D") => (
    <g transform={`translate(${lado === "E" ? 160 : 240} 640) rotate(${lado === "E" ? pose.pE : pose.pD})`}>
      <rect x={-27} y={0} width={54} height={160} rx={24} fill={v.roupa2} {...s} />
      <ellipse cx={lado === "E" ? -8 : 8} cy={163} rx={44} ry={24} fill={sapato} {...s} />
    </g>
  );

  return (
    <g transform={`translate(${pose.tremor} ${pose.bob}) rotate(${pose.incl} 200 ${PES_LOCAL})`}>
      {perna("E")}
      {perna("D")}
      <rect x={118} y={588} width={164} height={92} rx={36} fill={v.roupa2} {...s} />
      {tronco}
      <rect x={176} y={330} width={48} height={50} fill={pele} {...s} />
      {braco("E")}
      {braco("D")}
      <g transform={`translate(${CABECA_LOCAL.x} ${CABECA_LOCAL.y}) rotate(${pose.cabeca})`}>
        {cabeloAtras()}
        <circle cx={-148} cy={12} r={28} fill={pele} {...s} />
        <circle cx={148} cy={12} r={28} fill={pele} {...s} />
        <ellipse cx={0} cy={0} rx={150} ry={140} fill={pele} {...s} />
        {cabeloFrente()}
        <g transform={`translate(${ox * 10} 0)`}>
          {temBarba && (
            <path d="M -142 18 C -132 150 -60 178 0 178 C 60 178 132 150 142 18 C 112 92 60 116 0 116 C -60 116 -112 92 -142 18 Z" fill={v.cabelo} {...s} />
          )}
          {(expressao === "feliz" || expressao === "apaixonado") && (
            <>
              <ellipse cx={-96} cy={48} rx={26} ry={14} fill="#ff6b81" opacity={0.45} />
              <ellipse cx={96} cy={48} rx={26} ry={14} fill="#ff6b81" opacity={0.45} />
            </>
          )}
          {olho(-56, 0)}
          {olho(56, 1)}
          <rect x={-91} y={yE - 7} width={70} height={15} rx={7} fill={v.estilo_cabelo === "careca" ? LINHA : v.cabelo} stroke={LINHA} strokeWidth={4} transform={`rotate(${rE} -56 ${yE})`} />
          <rect x={21} y={yD - 7} width={70} height={15} rx={7} fill={v.estilo_cabelo === "careca" ? LINHA : v.cabelo} stroke={LINHA} strokeWidth={4} transform={`rotate(${rD} 56 ${yD})`} />
          <ellipse cx={0} cy={38} rx={17} ry={13} fill={sombraPele} />
          {temOculos && (
            <g fill="rgba(255,255,255,0.12)" stroke={LINHA} strokeWidth={8}>
              <circle cx={-56} cy={-5} r={56} />
              <circle cx={56} cy={-5} r={56} />
              <line x1={-4} x2={4} y1={-8} y2={-8} />
            </g>
          )}
          {acessorio === "bigode" && <path d="M -48 62 C -30 44 -8 50 0 58 C 8 50 30 44 48 62 C 30 66 10 66 0 62 C -10 66 -30 66 -48 62 Z" fill={v.cabelo} {...s} />}
          <g transform="translate(0 80)">
            {bocaAberta ? (
              <>
                <path d={`M -44 -4 L 44 -4 Q 42 ${fundo} 0 ${fundo} Q -42 ${fundo} -44 -4 Z`} fill="#5a1620" {...s} />
                {abertura > 0.3 && <ellipse cx={0} cy={fundo - 8} rx={22} ry={Math.min(10, fundo / 4)} fill="#e0566b" />}
                <rect x={-34} y={-2} width={68} height={8} fill="#fff" />
              </>
            ) : expressao === "feliz" || expressao === "apaixonado" ? (
              <path d="M -42 -8 Q 0 36 42 -8" fill="none" stroke={LINHA} strokeWidth={8} strokeLinecap="round" />
            ) : expressao === "triste" ? (
              <path d="M -30 16 Q 0 -8 30 16" fill="none" stroke={LINHA} strokeWidth={8} strokeLinecap="round" />
            ) : expressao === "bravo" ? (
              <path d="M -30 8 L 30 0" fill="none" stroke={LINHA} strokeWidth={8} strokeLinecap="round" />
            ) : expressao === "desconfiado" ? (
              <path d="M -30 6 Q 8 2 30 -8" fill="none" stroke={LINHA} strokeWidth={8} strokeLinecap="round" />
            ) : (
              <path d="M -26 0 Q 0 8 26 0" fill="none" stroke={LINHA} strokeWidth={8} strokeLinecap="round" />
            )}
          </g>
        </g>
      </g>
    </g>
  );
};
