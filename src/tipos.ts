// Formato do canal (canal.json) e do plano de um episódio (public/ep/<id>/plano.json).
// O plano sai do scripts/preparar_episodio.py e é o mesmo para o caminho 2D (Remotion) e 3D (Blender).

export type Acao =
  | "parado" | "falar" | "apontar" | "comemorar" | "susto" | "pensar"
  | "tchau" | "bracos_cruzados" | "andar" | "correr";

export type Expressao = "neutro" | "feliz" | "susto" | "bravo" | "triste" | "desconfiado" | "apaixonado";

export type EstiloCabelo = "careca" | "curto" | "topete" | "longo" | "coque" | "cacheado" | "bone";

export type Visual = {
  pele: string;
  cabelo: string;
  estilo_cabelo: EstiloCabelo;
  roupa: string; // camisa
  roupa2: string; // calça
  sapato?: string;
  altura?: number; // 0.8 a 1.2
  corpo?: "feijao" | "quadrado" | "pera";
  acessorio?: "nenhum" | "oculos" | "bigode" | "barba" | "oculos_barba";
  olhos?: string; // cor da íris
};

export type PersonagemCanal = {
  nome: string;
  papel?: string;
  voz: string; // voz do edge-tts, ex.: pt-BR-AntonioNeural
  velocidade?: string; // "+15%"
  tom?: string; // "+0Hz"
  cor_legenda?: string;
  visual: Visual;
};

// Cenário 2D: uma base pronta (quarto, rua, natureza, espaco, estudio, liso) com cores trocáveis, ou uma imagem.
export type Cenario = {
  base: "liso" | "quarto" | "rua" | "natureza" | "espaco" | "estudio" | "imagem";
  cores?: Partial<Record<"ceu" | "ceu2" | "chao" | "parede" | "detalhe", string>>;
  imagem?: string; // caminho dentro de public/, quando base = "imagem"
};

export type Canal = {
  nome: string;
  nicho: string;
  idioma: string;
  estilo: "2d" | "3d";
  publico?: string;
  cores?: { titulo?: string; destaque?: string; rotulo?: string };
  personagens: Record<string, PersonagemCanal>;
  cenarios?: Record<string, Cenario>;
};

export type Palavra = { p: string; ini: number; fim: number };

export type Fala = {
  quem: string;
  texto: string;
  audio: string; // caminho dentro de public/
  inicio: number; // segundos desde o começo da tomada
  duracao: number;
  palavras: Palavra[];
  boca: number[]; // abertura da boca 0..1 por quadro, desde o início da fala
};

export type NaCena = {
  quem: string;
  pos?: "esquerda" | "centro" | "direita" | number; // número = x em pixels (2D) ou metros (3D)
  para?: "esquerda" | "centro" | "direita" | number; // anda até aqui durante a tomada
  acao?: Acao;
  expressao?: Expressao;
  olhando?: "camera" | "esquerda" | "direita";
  escala?: number;
  virado?: boolean; // espelha (2D)
};

// Objeto que aparece por cima da cena: emoji, texto ou imagem de public/.
export type Objeto = {
  tipo: "emoji" | "texto" | "imagem";
  valor: string;
  x?: number; // 0..1080
  y?: number; // 0..1920
  tamanho?: number; // px
  entra?: number; // segundos desde o início da tomada
  anim?: "pop" | "cai" | "treme" | "cresce" | "voa";
  cor?: string;
};

export type Sfx = { som: string; em: number; volume?: number };

export type Tomada = {
  id: number;
  cenario?: string;
  personagens?: NaCena[];
  camera?: "aberto" | "medio" | "close";
  foco?: string; // quem a câmera enquadra em medio/close
  tremor?: number; // 0..1
  rotulo?: string; // texto amarelo do topo (degrau da escada)
  objetos?: Objeto[];
  na_tela?: string; // descrição livre para quem encena (não aparece no vídeo)
  falas: Fala[];
  sfx: Sfx[];
  inicio_quadro: number;
  quadros: number;
};

export type Plano = {
  id: string;
  titulo: string;
  titulo_capa?: string; // texto grande do primeiro quadro (gancho)
  descricao?: string;
  hashtags?: string[];
  musica?: string; // caminho dentro de public/, ex.: musica/tema.mp3
  thumb?: { tomada: number; segundo?: number; linhas: string[]; destaque?: number[] };
  estilo: "2d" | "3d";
  canal: Canal;
  fps: number;
  quadros: number;
  tomadas: Tomada[];
};

export const POSICOES_2D = { esquerda: 300, centro: 540, direita: 780 } as const;
