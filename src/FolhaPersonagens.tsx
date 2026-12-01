import { AbsoluteFill } from "remotion";
import { Personagem2D } from "./2d/Personagem2D";
import { contorno, fontFamily } from "./Textos";
import type { Canal, Expressao } from "./tipos";

// Folha de aprovação do elenco 2D: cada personagem em pé e em 3 expressões, com nome, papel e voz.
// O dono aprova esta folha ANTES do primeiro episódio.

const EXPRESSOES: Expressao[] = ["feliz", "susto", "bravo"];

export const FolhaPersonagens: React.FC<{ canal: Canal }> = ({ canal }) => {
  const elenco = Object.entries(canal.personagens);
  const largura = 1920 / Math.max(1, elenco.length);
  return (
    <AbsoluteFill style={{ background: "linear-gradient(#2b2d42, #1b1c2b)", fontFamily }}>
      <div style={{ position: "absolute", top: 30, width: "100%", textAlign: "center", fontSize: 54, fontWeight: 800, color: "#ffd23f", ...contorno, WebkitTextStroke: "8px #000" }}>
        {canal.nome} · elenco
      </div>
      {elenco.map(([chave, p], i) => (
        <div key={chave} style={{ position: "absolute", left: i * largura, top: 110, width: largura, height: 970, borderLeft: i ? "2px solid #ffffff22" : undefined }}>
          <svg width={largura} height={620} viewBox="-60 -80 520 930">
            <Personagem2D visual={p.visual} acao="tchau" expressao="feliz" boca={0} t={0.6} />
          </svg>
          <div style={{ display: "flex", justifyContent: "center", gap: 6 }}>
            {EXPRESSOES.map((e) => (
              <svg key={e} width={Math.min(150, largura / 3.3)} height={150} viewBox="20 40 360 360">
                <Personagem2D visual={p.visual} acao="parado" expressao={e} boca={e === "susto" ? 0.6 : 0} t={0.3} />
              </svg>
            ))}
          </div>
          <div style={{ textAlign: "center", color: "#fff", marginTop: 10 }}>
            <div style={{ fontSize: 40, fontWeight: 800, color: p.cor_legenda ?? "#ffd23f" }}>{p.nome}</div>
            <div style={{ fontSize: 24, opacity: 0.85 }}>{p.papel ?? chave}</div>
            <div style={{ fontSize: 20, opacity: 0.6 }}>voz: {p.voz}</div>
          </div>
        </div>
      ))}
    </AbsoluteFill>
  );
};
