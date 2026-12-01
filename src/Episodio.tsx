import { AbsoluteFill, Html5Audio, Img, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Cena2D } from "./2d/Cena2D";
import { Legenda, ObjetoNaTela, Rotulo, Titulo } from "./Textos";
import type { Plano, Tomada } from "./tipos";

// O episódio inteiro: cada tomada (desenhada em 2D ou vinda do Blender em 3D) + falas, legendas, rótulos,
// objetos na tela, efeitos sonoros, um whoosh em cada corte e a trilha.

const nomeTomada = (t: Tomada) => `tomada-${String(t.id).padStart(2, "0")}`;

const Tomada2D: React.FC<{ plano: Plano; tomada: Tomada }> = ({ plano, tomada }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return <Cena2D tomada={tomada} canal={plano.canal} t={frame / fps} fps={fps} />;
};

// 3D: um JPG por quadro, renderizado pelo Blender (blender/renderizar_tomada.py).
const Tomada3D: React.FC<{ plano: Plano; tomada: Tomada }> = ({ plano, tomada }) => {
  const q = Math.min(useCurrentFrame(), tomada.quadros - 1);
  return <Img src={staticFile(`ep/${plano.id}/${nomeTomada(tomada)}/${String(q).padStart(4, "0")}.jpg`)} style={{ width: 1080, height: 1920 }} />;
};

// Onde um objeto sem "y" fica em cada plano, sem cobrir rosto, rótulo (y 300-370) nem legenda (y 1100-1248):
// medio = entre o rótulo e o cabelo; close = no peito, abaixo da legenda; aberto = no céu.
export const Y_OBJETO = { medio: 480, close: 1340, aberto: 560 } as const;

export const Episodio: React.FC<{ plano: Plano }> = ({ plano }) => {
  const { fps } = useVideoConfig();
  const cores = { titulo: "#ffd23f", destaque: "#ff3b3b", rotulo: "#ffd23f", ...plano.canal.cores };
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {plano.tomadas.map((tomada, i) => (
        <Sequence key={tomada.id} from={tomada.inicio_quadro} durationInFrames={tomada.quadros}>
          {plano.estilo === "3d" ? <Tomada3D plano={plano} tomada={tomada} /> : <Tomada2D plano={plano} tomada={tomada} />}
          {(tomada.objetos ?? []).map((o, j) => (
            <ObjetoNaTela key={j} objeto={o} yPadrao={Y_OBJETO[tomada.camera ?? "medio"]} imagem={(src) => staticFile(src)} />
          ))}
          {i === 0 && plano.titulo_capa ? <Titulo texto={plano.titulo_capa} cor={cores.titulo} /> : tomada.rotulo ? <Rotulo texto={tomada.rotulo} cor={cores.rotulo} /> : null}
          {tomada.falas.map((f, j) => {
            const inicio = Math.round(f.inicio * fps);
            const proxima = tomada.falas[j + 1];
            const ate = proxima ? proxima.inicio - f.inicio : 99;
            return (
              <Sequence key={j} from={inicio} durationInFrames={Math.max(1, tomada.quadros - inicio)}>
                <Html5Audio src={staticFile(f.audio)} />
                <Legenda fala={f} ate={ate} cor={plano.canal.personagens[f.quem]?.cor_legenda ?? cores.titulo} />
              </Sequence>
            );
          })}
          {tomada.sfx.map((s, j) => (
            <Sequence key={`s${j}`} from={Math.max(0, Math.round(s.em * fps))}>
              <Html5Audio src={staticFile(`sons/${s.som}.wav`)} volume={s.volume ?? 0.45} />
            </Sequence>
          ))}
          {i > 0 && <Html5Audio src={staticFile("sons/whoosh.wav")} volume={0.18} />}
        </Sequence>
      ))}
      {plano.musica && <Html5Audio src={staticFile(plano.musica)} volume={0.07} loop />}
    </AbsoluteFill>
  );
};
