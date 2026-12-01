import { Composition, Still } from "remotion";
import { Episodio } from "./Episodio";
import { FolhaPersonagens } from "./FolhaPersonagens";
import { Thumb, type ThumbProps } from "./Thumb";
import type { Canal, Plano } from "./tipos";

const canalVazio: Canal = { nome: "Meu canal", nicho: "", idioma: "pt-BR", estilo: "2d", personagens: {} };
const planoVazio: Plano = { id: "vazio", titulo: "", estilo: "2d", canal: canalVazio, fps: 24, quadros: 24, tomadas: [] };

export const Root: React.FC = () => (
  <>
    <Composition
      id="Episodio"
      component={Episodio}
      width={1080}
      height={1920}
      fps={24}
      durationInFrames={24}
      defaultProps={{ plano: planoVazio }}
      calculateMetadata={({ props }) => ({ durationInFrames: Math.max(1, props.plano.quadros), fps: props.plano.fps })}
    />
    <Composition
      id="Thumb"
      component={Thumb}
      width={1080}
      height={1920}
      fps={24}
      durationInFrames={1}
      defaultProps={{ plano: planoVazio, formato: "vertical" } satisfies ThumbProps}
      calculateMetadata={({ props }) => (props.formato === "horizontal" ? { width: 1280, height: 720 } : { width: 1080, height: 1920 })}
    />
    <Still id="FolhaPersonagens" component={FolhaPersonagens} width={1920} height={1080} defaultProps={{ canal: canalVazio }} />
  </>
);
