import { Easing, interpolate } from "remotion";
import type { Canal, NaCena, Tomada } from "../tipos";
import { POSICOES_2D } from "../tipos";
import { Cenario2D, PISO } from "./Cenario2D";
import { CABECA_LOCAL, PES_LOCAL, Personagem2D } from "./Personagem2D";

// Uma tomada 2D: cenário + personagens + câmera (aberto, medio, close), tudo calculado a partir do tempo.

const ESCALA_BASE = 0.85;

export const xDe = (pos: NaCena["pos"]) => (typeof pos === "number" ? pos : POSICOES_2D[pos ?? "centro"]);

// Quem está falando no segundo t da tomada, e a abertura de boca dele.
export function falaNoTempo(tomada: Tomada, t: number, fps: number) {
  for (const f of tomada.falas) {
    if (t >= f.inicio && t <= f.inicio + f.duracao) {
      const q = Math.floor((t - f.inicio) * fps);
      return { quem: f.quem, boca: f.boca[q] ?? 0 };
    }
  }
  return null;
}

function posicaoNoTempo(p: NaCena, t: number, duracao: number) {
  const x0 = xDe(p.pos);
  if (p.para === undefined) return { x: x0, andando: false };
  const x1 = xDe(p.para);
  const k = interpolate(t, [0, duracao * 0.85], [0, 1], { extrapolateRight: "clamp", easing: Easing.inOut(Easing.quad) });
  return { x: x0 + (x1 - x0) * k, andando: k > 0 && k < 1 };
}

export const Cena2D: React.FC<{ tomada: Tomada; canal: Canal; t: number; fps: number; semCamera?: boolean }> = ({ tomada, canal, t, fps, semCamera }) => {
  const duracao = tomada.quadros / fps;
  const nomeCenario = tomada.cenario ?? "liso";
  const cenario = canal.cenarios?.[nomeCenario] ?? { base: (["liso", "quarto", "rua", "natureza", "espaco", "estudio"].includes(nomeCenario) ? nomeCenario : "liso") as "liso" };
  const falando = falaNoTempo(tomada, t, fps);
  const elenco = tomada.personagens ?? [];

  const colocados = elenco.map((p, i) => {
    const pc = canal.personagens[p.quem];
    const { x, andando } = posicaoNoTempo(p, t, duracao);
    const e = ESCALA_BASE * (p.escala ?? 1) * (pc?.visual.altura ?? 1);
    return { p, pc, x, e, andando, i };
  });

  // Câmera: aproxima no personagem em foco e não deixa aparecer a borda do cenário.
  const focoNome = tomada.foco ?? falando?.quem ?? tomada.falas[0]?.quem ?? elenco[0]?.quem;
  const foco = colocados.find((c) => c.p.quem === focoNome) ?? colocados[0];
  const plano = tomada.camera ?? "medio";
  const zoomBase = plano === "close" ? 2.7 : plano === "medio" ? 1.75 : 1;
  const zoom = zoomBase * (1 + 0.035 * (t / Math.max(0.1, duracao)));
  let px = 540;
  let py = 960;
  let alvoY = 960;
  if (foco && plano !== "aberto") {
    px = foco.x;
    py = plano === "close" ? PISO + foco.e * (CABECA_LOCAL.y - PES_LOCAL) : PISO + foco.e * (330 - PES_LOCAL);
    alvoY = plano === "close" ? 780 : 1050; // cabelo abaixo do rótulo (y 380), rosto acima da legenda (y 1100)
  }
  const tremor = (tomada.tremor ?? 0) * 18;
  let tx = 540 - zoom * px + Math.sin(t * 47) * tremor;
  let ty = alvoY - zoom * py + Math.cos(t * 53) * tremor;
  tx = Math.min(0, Math.max(1080 - zoom * 1080, tx));
  ty = Math.min(0, Math.max(1920 - zoom * 1920, ty));
  const transformCamera = semCamera ? "" : `translate(${tx} ${ty}) scale(${zoom})`;

  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
      <g transform={transformCamera}>
        <Cenario2D cenario={cenario} t={t} />
        {colocados.map(({ p, pc, x, e, andando, i }) => {
          if (!pc) return null;
          const fala = falando?.quem === p.quem;
          const acao = p.acao ?? (andando ? "andar" : fala ? "falar" : "parado");
          // Quem não fala olha para quem está falando.
          const outro = falando && !fala ? colocados.find((c) => c.p.quem === falando.quem) : undefined;
          const olharX = p.olhando === "esquerda" ? -0.8 : p.olhando === "direita" ? 0.8 : outro ? Math.sign(outro.x - x) * 0.7 : undefined;
          const espelho = p.virado ? -1 : 1;
          return (
            <g key={`${p.quem}-${i}`}>
              <ellipse cx={x} cy={PISO + 6} rx={120 * e} ry={22 * e} fill="#000" opacity={0.22} />
              <g transform={`translate(${x} ${PISO}) scale(${e * espelho} ${e}) translate(-200 -${PES_LOCAL})`}>
                <Personagem2D visual={pc.visual} acao={acao} expressao={p.expressao ?? "neutro"} boca={fala ? falando!.boca : 0} t={t} olharX={olharX} semente={i * 1.3} />
              </g>
            </g>
          );
        })}
      </g>
    </svg>
  );
};
