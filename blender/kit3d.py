"""Biblioteca 3D do kit: personagem estilo brinquedo, cenários, luz, câmera e animação quadro a quadro.

Lê o mesmo "visual" do canal.json que o caminho 2D usa, então o elenco é um só nos dois estilos.
Unidades em metros. O personagem olha para -Y (para a câmera); a câmera fica em -Y olhando para +Y.

Para o nicho pedir algo que não existe aqui (chapéu de chef, bicho, carro), crie uma função nova
neste arquivo ou em blender/props_<id>.py e chame da encenação do episódio (ver criar-episodio/references/3d.md).
"""

import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector

POSICOES = {"esquerda": -0.75, "centro": 0.0, "direita": 0.75}


# ---------- utilidades ----------

def srgb(hexcor):
    h = hexcor.lstrip("#")
    c = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


def escurecer(hexcor, f=0.8):
    h = hexcor.lstrip("#")
    return "#" + "".join(f"{max(0, min(255, round(int(h[i:i + 2], 16) * f))):02x}" for i in (0, 2, 4))


_mats = {}


def material(cor, rug=0.55, emissao=0.0):
    chave = (cor, rug, emissao)
    if chave in _mats:
        return _mats[chave]
    m = bpy.data.materials.new(f"mat_{cor}_{emissao}")
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = srgb(cor)
    bsdf.inputs["Roughness"].default_value = rug
    if emissao:
        bsdf.inputs["Emission Color"].default_value = srgb(cor)
        bsdf.inputs["Emission Strength"].default_value = emissao
    _mats[chave] = m
    return m


def _objeto(nome, bm, mat, col):
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(nome, me)
    ob.data.materials.append(mat)
    col.objects.link(ob)
    return ob


def esfera(nome, loc, esc, cor, col, rug=0.55, emissao=0.0, segs=32):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=segs // 2, radius=1.0)
    ob = _objeto(nome, bm, material(cor, rug, emissao), col)
    ob.location = loc
    ob.scale = esc if isinstance(esc, (tuple, list)) else (esc, esc, esc)
    return ob


def cilindro(nome, loc, raio, altura, cor, col, rot=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=raio, radius2=raio, depth=altura)
    ob = _objeto(nome, bm, material(cor), col)
    ob.location = loc
    ob.rotation_euler = rot
    return ob


def caixa(nome, loc, tam, cor, col, emissao=0.0, rug=0.7):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    ob = _objeto(nome, bm, material(cor, rug, emissao), col)
    for p in ob.data.polygons:
        p.use_smooth = False
    ob.location = loc
    ob.scale = tam
    return ob


def vazio(nome, loc, col):
    ob = bpy.data.objects.new(nome, None)
    ob.location = loc
    col.objects.link(ob)
    bpy.context.view_layer.update()
    return ob


def prender(filho, pai):
    bpy.context.view_layer.update()
    filho.parent = pai
    filho.matrix_parent_inverse = pai.matrix_world.inverted()


def calota(nome, loc, esc, cor, col, frente=0.5, tras=-0.35):
    """Esfera cortada por um plano inclinado: o cabelo cobre o topo e a nuca, e deixa o rosto livre."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=1.0)
    # Corte pelo plano z = frente + k*(y+1): bisect deixa a borda lisa (apagar vértices deixava degraus)
    k = (tras - frente) / 2
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, frente + k), plane_no=(0, -k, 1), clear_inner=True)
    ob = _objeto(nome, bm, material(cor), col)
    ob.location = loc
    ob.scale = esc
    return ob


# ---------- cena ----------

def limpar_cena(fps=24, largura=1080, altura=1920, rascunho=False):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()
    cena = bpy.context.scene
    try:
        cena.render.engine = "BLENDER_EEVEE"
    except TypeError:
        cena.render.engine = "BLENDER_EEVEE_NEXT"
    cena.eevee.taa_render_samples = 8 if rascunho else 24
    cena.render.resolution_x = largura
    cena.render.resolution_y = altura
    cena.render.resolution_percentage = 50 if rascunho else 100
    cena.render.fps = fps
    cena.render.image_settings.file_format = "PNG"
    cena.render.image_settings.color_mode = "RGB"
    cena.view_settings.view_transform = "Standard"  # cores de brinquedo, sem o desbotado do AgX
    cena.view_settings.look = "None"
    if cena.world is None:
        cena.world = bpy.data.worlds.new("mundo")
    cena.world.use_nodes = True
    return cena


def ceu(cena, cor, forca=0.7):
    fundo = cena.world.node_tree.nodes.get("Background")
    fundo.inputs["Color"].default_value = srgb(cor)
    fundo.inputs["Strength"].default_value = forca


def luzes(cena, col, forca=1.0):
    def luz(nome, tipo, loc, rot, energia, tam=None, cor=(1, 1, 1)):
        d = bpy.data.lights.new(nome, tipo)
        d.energy = energia * forca
        d.color = cor
        if tam:
            d.size = tam
        ob = bpy.data.objects.new(nome, d)
        ob.location = loc
        ob.rotation_euler = [math.radians(a) for a in rot]
        col.objects.link(ob)
        return ob

    luz("sol", "SUN", (0, 0, 10), (50, 0, -25), 3.2, cor=(1, 0.97, 0.92))
    luz("chave", "AREA", (-2.2, -3.0, 2.8), (60, 0, -35), 420, tam=2.5)
    luz("contra", "AREA", (2.0, 2.5, 2.6), (-55, 0, 145), 260, tam=2.0, cor=(0.85, 0.92, 1))


PADRAO = {
    "liso": dict(ceu="#8fd3ff", ceu2="#e8f7ff", chao="#9bd17a", parede="#ffffff", detalhe="#ffd23f"),
    "quarto": dict(ceu="#7cc4ff", ceu2="#bfe4ff", chao="#b9824f", parede="#7a8fd6", detalhe="#ff6b6b"),
    "rua": dict(ceu="#6ec3ff", ceu2="#d8f0ff", chao="#585c66", parede="#e3b26b", detalhe="#ffffff"),
    "natureza": dict(ceu="#5fb8ff", ceu2="#d9f3ff", chao="#6cc24a", parede="#3f9a3a", detalhe="#ffe066"),
    "espaco": dict(ceu="#05010f", ceu2="#24104a", chao="#8b8b99", parede="#ff8c42", detalhe="#ffffff"),
    "estudio": dict(ceu="#14121c", ceu2="#2d2340", chao="#1c1a24", parede="#ff3d7f", detalhe="#45d0ff"),
}


def cenario(cena, nome, canal, raiz_projeto, col):
    """Monta um dos cenários base (os mesmos do 2D) com as cores do canal.json."""
    cfg = (canal.get("cenarios") or {}).get(nome) or {"base": nome if nome in PADRAO else "liso"}
    base = cfg.get("base", "liso")
    if base == "imagem":
        caminho = str(raiz_projeto / "public" / cfg["imagem"])
        img = bpy.data.images.load(caminho)
        m = bpy.data.materials.new("fundo_imagem")
        m.use_nodes = True
        nt = m.node_tree
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = img
        emi = nt.nodes.new("ShaderNodeEmission")
        nt.links.new(tex.outputs["Color"], emi.inputs["Color"])
        nt.links.new(emi.outputs["Emission"], nt.nodes["Material Output"].inputs["Surface"])
        bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 6, 3.5), rotation=(math.radians(90), 0, 0))
        ob = bpy.context.active_object
        ob.scale = (6.0, 10.6, 1)
        ob.data.materials.append(m)
        ceu(cena, "#000000", 0.3)
        caixa("chao", (0, 0, -0.05), (30, 30, 0.1), "#555555", col)
        luzes(cena, col)
        return
    c = dict(PADRAO[base], **(cfg.get("cores") or {}))
    rnd = random.Random(7)
    ceu(cena, c["ceu"], 0.08 if base in ("espaco", "estudio") else 0.8)
    caixa("chao", (0, 0, -0.05), (40, 40, 0.1), c["chao"], col)

    if base == "liso":
        caixa("fundo", (0, 7, 4), (40, 0.1, 10), c["ceu2"], col, emissao=0.6)
    elif base == "quarto":
        caixa("parede", (0, 2.2, 2.5), (12, 0.1, 5), c["parede"], col)
        caixa("parede_lado", (-3.2, 0, 2.5), (0.1, 12, 5), escurecer(c["parede"], 0.85), col)
        caixa("janela", (1.4, 2.14, 1.7), (1.1, 0.02, 1.2), c["ceu"], col, emissao=1.5)
        caixa("moldura_h", (1.4, 2.12, 1.7), (1.15, 0.04, 0.06), "#ffffff", col)
        caixa("moldura_v", (1.4, 2.12, 1.7), (0.06, 0.04, 1.25), "#ffffff", col)
        caixa("poster", (-1.4, 2.13, 1.9), (0.7, 0.02, 0.95), c["detalhe"], col)
        caixa("cama", (-2.0, 1.3, 0.25), (1.6, 1.4, 0.5), "#ffffff", col)
        caixa("coberta", (-2.0, 1.1, 0.42), (1.62, 1.0, 0.2), c["detalhe"], col)
        caixa("travesseiro", (-2.4, 1.75, 0.6), (0.6, 0.35, 0.18), "#f4f4f4", col)
    elif base == "rua":
        caixa("calcada", (0, 1.6, 0.06), (40, 2.0, 0.12), "#c9c9cf", col)
        for i in range(-3, 4):
            h = rnd.uniform(4, 9)
            x = i * 3.4 + rnd.uniform(-0.3, 0.3)
            cor = escurecer(c["parede"], rnd.choice((0.75, 0.9, 1.05)))
            caixa(f"predio{i}", (x, 5.5, h / 2), (3.0, 3.0, h), cor, col)
            for a in range(int(h // 1.4)):
                for b in range(3):
                    acesa = rnd.random() > 0.6
                    caixa(f"jan{i}_{a}_{b}", (x - 0.9 + b * 0.9, 3.98, 1.0 + a * 1.4), (0.5, 0.02, 0.7),
                          "#ffe38a" if acesa else "#9fd0f5", col, emissao=1.2 if acesa else 0.3)
        for i in range(-6, 7):
            caixa(f"faixa{i}", (i * 2.0, -1.2, 0.005), (1.0, 0.15, 0.01), c["detalhe"], col)
    elif base == "natureza":
        esfera("sol", (6, 30, 14), 2.5, c["detalhe"], col, emissao=4.0)
        for i, (x, y, r) in enumerate(((-8, 18, 7), (6, 22, 9), (16, 16, 6))):
            esfera(f"morro{i}", (x, y, -r * 0.55), (r, r, r * 0.8), escurecer(c["parede"], 0.9 + 0.1 * i), col)
        for i, (x, y) in enumerate(((2.6, 3.0), (-3.0, 4.0), (4.0, 6.5))):
            cilindro(f"tronco{i}", (x, y, 0.8), 0.15, 1.6, "#8b5a2b", col)
            esfera(f"copa{i}", (x, y, 2.0), 0.9, c["parede"], col)
    elif base == "espaco":
        bm = bmesh.new()
        for _ in range(350):
            ang, alt = rnd.uniform(-1.2, 1.2), rnd.uniform(-0.1, 1.2)
            centro = Vector((math.sin(ang) * 40, math.cos(ang) * 40, math.sin(alt) * 30))
            bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rnd.uniform(0.05, 0.14), matrix=Matrix.Translation(centro))
        _objeto("estrelas", bm, material(c["detalhe"], emissao=8.0), col)
        esfera("planeta", (4, 25, 9), 3.5, c["parede"], col)
        bpy.ops.mesh.primitive_torus_add(major_radius=5.5, minor_radius=0.25, location=(4, 25, 9), rotation=(math.radians(70), math.radians(15), 0))
        anel = bpy.context.active_object
        anel.data.materials.append(material(escurecer(c["parede"], 1.25)))
        bpy.data.objects["chao"].hide_render = True
        esfera("lua", (0, 0, -30), (40, 40, 30), c["chao"], col, rug=0.9, segs=64)
        for i in range(12):
            esfera(f"cratera{i}", (rnd.uniform(-6, 6), rnd.uniform(0, 8), 0.0), (rnd.uniform(0.3, 0.8),) * 2 + (0.05,), escurecer(c["chao"], 0.75), col)
    elif base == "estudio":
        caixa("fundo", (0, 3.5, 3), (16, 0.1, 6), c["ceu2"], col)
        for i, x in enumerate((-2.2, 2.2)):
            caixa(f"barra{i}", (x, 3.3, 2.2), (0.18, 0.1, 4.0), c["detalhe"], col, emissao=3.0)
        d = bpy.data.lights.new("spot", "SPOT")
        d.energy = 900
        d.color = srgb(c["parede"])[:3]
        d.spot_size = math.radians(55)
        ob = bpy.data.objects.new("spot", d)
        ob.location = (0, 2.5, 4.5)
        ob.rotation_euler = (math.radians(-35), 0, 0)
        col.objects.link(ob)
    luzes(cena, col, forca=1.0 if base not in ("espaco",) else 0.8)


# ---------- personagem ----------

class Boneco:
    """Personagem montado a partir do visual do canal.json. self.raiz fica nos pés."""

    def __init__(self, chave, visual, col):
        v = visual
        self.v = v
        pele, cabelo, roupa, roupa2 = v["pele"], v["cabelo"], v["roupa"], v["roupa2"]
        sapato = v.get("sapato", "#2a2a2e")
        self.raiz = vazio(f"{chave}", (0, 0, 0), col)
        r = self.raiz

        def p(ob, pai=None):
            prender(ob, pai or r)
            return ob

        # pernas (pivô no quadril, giram para frente/trás)
        self.pernas = []
        for lado, x in (("E", -0.09), ("D", 0.09)):
            piv = p(vazio(f"{chave}_perna{lado}", (x, 0, 0.36), col))
            p(cilindro(f"{chave}_coxa{lado}", (x, 0, 0.2), 0.065, 0.34, roupa2, col), piv)
            p(esfera(f"{chave}_sapato{lado}", (x, -0.03, 0.045), (0.08, 0.12, 0.05), sapato, col), piv)
            self.pernas.append(piv)
        p(esfera(f"{chave}_quadril", (0, 0, 0.4), (0.17, 0.13, 0.1), roupa2, col))
        corpo = v.get("corpo", "feijao")
        esc_corpo = {"feijao": (0.19, 0.15, 0.25), "quadrado": (0.22, 0.16, 0.24), "pera": (0.21, 0.17, 0.25)}[corpo]
        p(esfera(f"{chave}_tronco", (0, 0, 0.56), esc_corpo, roupa, col))

        # braços (pivô no ombro, giram no plano da frente)
        self.bracos = []
        for lado, x in (("E", -0.2), ("D", 0.2)):
            piv = p(vazio(f"{chave}_braco{lado}", (x, 0, 0.72), col))
            p(esfera(f"{chave}_ombro{lado}", (x, 0, 0.72), 0.058, roupa, col), piv)
            p(cilindro(f"{chave}_braco{lado}_m", (x, 0, 0.55), 0.048, 0.34, roupa, col), piv)
            p(esfera(f"{chave}_mao{lado}", (x, 0, 0.36), 0.065, pele, col), piv)
            self.bracos.append(piv)

        # cabeça
        self.cabeca = p(vazio(f"{chave}_cabeca", (0, 0, 0.98), col))
        c = self.cabeca
        hz = 1.0
        p(esfera(f"{chave}_cranio", (0, 0, hz), (0.3, 0.28, 0.28), pele, col), c)
        for x in (-0.29, 0.29):
            p(esfera(f"{chave}_orelha{x}", (x, 0, hz), (0.05, 0.04, 0.065), pele, col), c)
        p(esfera(f"{chave}_nariz", (0, -0.28, hz - 0.035), (0.04, 0.03, 0.032), escurecer(pele, 0.85), col), c)
        self.olhos = []
        self.pupilas = []
        for lado, x in (("E", -0.1), ("D", 0.1)):
            olho = p(vazio(f"{chave}_olho{lado}", (x, -0.25, hz + 0.02), col), c)
            p(esfera(f"{chave}_branco{lado}", (x, -0.245, hz + 0.02), (0.075, 0.045, 0.088), "#ffffff", col, rug=0.2), olho)
            pup = p(vazio(f"{chave}_pupila{lado}", (x, -0.285, hz + 0.02), col), olho)
            p(esfera(f"{chave}_iris{lado}", (x, -0.284, hz + 0.02), (0.044, 0.012, 0.046), v.get("olhos", "#5b3a1e"), col, rug=0.2), pup)
            p(esfera(f"{chave}_pupilap{lado}", (x, -0.293, hz + 0.02), (0.024, 0.008, 0.026), "#101010", col, rug=0.1), pup)
            p(esfera(f"{chave}_brilho{lado}", (x + 0.015, -0.298, hz + 0.045), 0.008, "#ffffff", col, emissao=2.0), pup)
            self.olhos.append(olho)
            self.pupilas.append(pup)
        self.sobrancelhas = []
        cor_sobr = "#1d1b22" if v["estilo_cabelo"] == "careca" else escurecer(cabelo, 0.8)
        for lado, x in (("E", -0.1), ("D", 0.1)):
            s = p(caixa(f"{chave}_sobr{lado}", (x, -0.262, hz + 0.13), (0.11, 0.025, 0.024), cor_sobr, col), c)
            self.sobrancelhas.append(s)
        barba = v.get("acessorio") in ("barba", "oculos_barba")
        # sorriso de boca fechada: meia rosca (só aparece em feliz/apaixonado sem falar)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.055, minor_radius=0.011, major_segments=32, minor_segments=8,
                                         location=(0, -0.268 if not barba else -0.282, hz - 0.07), rotation=(math.radians(90), 0, 0))
        sorriso = bpy.context.active_object
        sorriso.name = f"{chave}_sorriso"
        bm = bmesh.new()
        bm.from_mesh(sorriso.data)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > 0.012], context="VERTS")  # fica só a metade de baixo: U
        bm.to_mesh(sorriso.data)
        bm.free()
        sorriso.data.materials.append(material("#3a0d14", 0.4))
        for colecao in list(sorriso.users_collection):
            colecao.objects.unlink(sorriso)
        col.objects.link(sorriso)
        self.sorriso = p(sorriso, c)
        self.boca = p(esfera(f"{chave}_boca", (0, -0.282 if not barba else -0.29, hz - 0.11), (0.07, 0.02, 0.012), "#3a0d14", col, rug=0.4), c)

        # cabelo
        estilo = v["estilo_cabelo"]
        cab = lambda nome, loc, esc: p(esfera(f"{chave}_{nome}", loc, esc, cabelo, col), c)
        if estilo in ("curto", "topete", "longo", "coque", "cacheado"):
            p(calota(f"{chave}_cabelo", (0, 0, hz), (0.315, 0.295, 0.295), cabelo, col), c)
        if estilo == "topete":
            cab("topete", (0.03, -0.14, hz + 0.27), (0.17, 0.13, 0.09))
        elif estilo == "longo":
            cab("cabelo_tras", (0, 0.12, hz - 0.12), (0.3, 0.16, 0.34))
        elif estilo == "coque":
            cab("coque", (0, 0.1, hz + 0.3), (0.11, 0.11, 0.11))
        elif estilo == "cacheado":
            for i in range(12):
                a = math.pi * i / 11
                cab(f"cacho{i}", (math.cos(a) * 0.27, 0.05, hz + math.sin(a) * 0.24 + 0.02), (0.09, 0.09, 0.09))
        elif estilo == "bone":
            p(calota(f"{chave}_bone", (0, 0, hz), (0.31, 0.29, 0.29), roupa, col, frente=0.35, tras=0.1), c)
            p(esfera(f"{chave}_aba", (0, -0.28, hz + 0.13), (0.2, 0.16, 0.015), escurecer(roupa, 0.8), col), c)

        # acessórios
        if barba:
            cab("barba", (0, -0.07, hz - 0.2), (0.27, 0.22, 0.16))
        if v.get("acessorio") == "bigode":
            cab("bigode", (0, -0.29, hz - 0.075), (0.08, 0.02, 0.022))
        if v.get("acessorio") in ("oculos", "oculos_barba"):
            for x in (-0.1, 0.1):
                bpy.ops.mesh.primitive_torus_add(major_radius=0.09, minor_radius=0.012, location=(x, -0.3, hz + 0.02), rotation=(math.radians(90), 0, 0))
                aro = bpy.context.active_object
                aro.data.materials.append(material("#1d1b22", 0.3))
                for colecao in list(aro.users_collection):
                    colecao.objects.unlink(aro)
                col.objects.link(aro)
                p(aro, c)
            p(caixa(f"{chave}_ponte", (0, -0.3, hz + 0.03), (0.03, 0.01, 0.01), "#1d1b22", col), c)

        # posição de repouso dos olhos e sobrancelhas: a animação soma deslocamentos a ela
        self.base = {ob.name: Vector(ob.location) for ob in self.pupilas + self.sobrancelhas}
        altura = v.get("altura", 1.0)
        self.raiz.scale = (altura, altura, altura)
        self.altura = altura


EXPRESSOES = {
    # rotação das sobrancelhas (graus, esq/dir), altura extra, abertura base da boca, olho (escala z)
    "neutro": (0, 0, 0.0, 0.0, 1.0),
    "feliz": (-6, 6, 0.01, 0.0, 0.85),
    "susto": (-4, 4, 0.03, 0.55, 1.15),
    "bravo": (-20, 20, -0.01, 0.0, 0.8),
    "triste": (16, -16, 0.0, 0.0, 0.75),
    "desconfiado": (-8, 12, -0.01, 0.0, 0.55),
    "apaixonado": (-8, 8, 0.015, 0.0, 1.0),
}


def pose(acao, t, boca):
    """Mesma lógica do src/2d/Personagem2D.tsx (graus)."""
    p = dict(bE=8 + math.sin(t * 1.3) * 2, bD=8 + math.sin(t * 1.3 + 1) * 2, pE=0, pD=0,
             bob=math.sin(t * 2.4) * 0.006, incl=0, tremor=0, olharX=math.sin(t * 0.5) * 0.25, olharY=0, cabeca=math.sin(t * 0.8) * 2)
    if acao == "falar":
        p.update(bE=14 + math.sin(t * 3.1) * 8, bD=30 + math.sin(t * 4.3) * 16 + boca * 12, cabeca=math.sin(t * 2.6) * 4)
    elif acao == "apontar":
        p.update(bD=95 + math.sin(t * 2) * 3, olharX=0.8)
    elif acao == "comemorar":
        p.update(bE=155 + math.sin(t * 12) * 12, bD=155 + math.sin(t * 12 + 1.5) * 12, bob=abs(math.sin(t * 6)) * 0.06)
    elif acao == "susto":
        p.update(bE=125, bD=125, tremor=math.sin(t * 50) * 0.008, bob=0.015)
    elif acao == "pensar":
        p.update(bD=160, bE=-25, olharX=0.5, olharY=0.7, cabeca=6)
    elif acao == "tchau":
        p.update(bD=150 + math.sin(t * 10) * 18)
    elif acao == "bracos_cruzados":
        p.update(bE=-38, bD=-38)
    elif acao == "andar":
        c = math.sin(t * 7)
        p.update(bE=8 + c * 22, bD=8 - c * 22, pE=c * 20, pD=-c * 20, bob=abs(c) * 0.015)
    elif acao == "correr":
        c = math.sin(t * 13)
        p.update(bE=20 + c * 45, bD=20 - c * 45, pE=c * 35, pD=-c * 35, bob=abs(c) * 0.035, incl=8)
    return p


def piscar(t, semente):
    ciclo = (t + semente + 0.9) % 3.4
    return math.sin(ciclo / 0.14 * math.pi) if ciclo < 0.14 else 0.0


def animar(boneco, q, t, acao, expressao, boca, x, olhar_x=None, semente=0.0):
    """Aplica a pose do quadro q e grava os keyframes."""
    po = pose(acao, t, boca)
    rE, rD, dy, boca_base, olho_z = EXPRESSOES.get(expressao, EXPRESSOES["neutro"])
    ox = po["olharX"] if olhar_x is None else olhar_x
    r = boneco.raiz
    r.location = (x + po["tremor"], 0, po["bob"])
    r.rotation_euler = (math.radians(-po["incl"]), 0, 0)
    r.keyframe_insert("location", frame=q)
    r.keyframe_insert("rotation_euler", frame=q)
    bE, bD = boneco.bracos
    bE.rotation_euler = (0, math.radians(po["bE"]), 0)
    bD.rotation_euler = (0, -math.radians(po["bD"]), 0)
    for b in (bE, bD):
        b.keyframe_insert("rotation_euler", frame=q)
    pE, pD = boneco.pernas
    pE.rotation_euler = (math.radians(po["pE"]), 0, 0)
    pD.rotation_euler = (math.radians(po["pD"]), 0, 0)
    for pp in (pE, pD):
        pp.keyframe_insert("rotation_euler", frame=q)
    c = boneco.cabeca
    c.rotation_euler = (0, math.radians(po["cabeca"]), math.radians(-ox * 12))
    c.keyframe_insert("rotation_euler", frame=q)
    fecha = piscar(t, semente)
    for olho in boneco.olhos:
        olho.scale = (1, 1, max(0.08, olho_z * (1 - fecha)))
        olho.keyframe_insert("scale", frame=q)
    for pup in boneco.pupilas:
        pup.location = boneco.base[pup.name] + Vector((ox * 0.025, 0, po["olharY"] * 0.025))
        pup.keyframe_insert("location", frame=q)
    for s, ang in zip(boneco.sobrancelhas, (rE, rD)):
        s.rotation_euler = (0, math.radians(ang), 0)
        s.location = boneco.base[s.name] + Vector((0, 0, dy))
        s.keyframe_insert("rotation_euler", frame=q)
        s.keyframe_insert("location", frame=q)
    abertura = max(boca, boca_base)
    sorri = expressao in ("feliz", "apaixonado") and abertura < 0.06
    boneco.boca.scale = (0.0001,) * 3 if sorri else (0.07 + abertura * 0.008, 0.016, 0.01 + abertura * 0.03)
    boneco.boca.keyframe_insert("scale", frame=q)
    boneco.sorriso.scale = (1, 1, 1) if sorri else (0.0001,) * 3
    boneco.sorriso.keyframe_insert("scale", frame=q)


def camera(cena, col, plano, alvo_x, altura_foco, quadros, tremor=0.0):
    """Câmera vertical 9:16 com lente de 50 mm. Rosto entre y 460 e 1100 do quadro, acima da legenda."""
    dados = bpy.data.cameras.new("camera")
    dados.lens = 50
    dados.sensor_fit = "VERTICAL"
    dados.sensor_height = 36
    cam = bpy.data.objects.new("camera", dados)
    col.objects.link(cam)
    cena.camera = cam
    a = altura_foco
    # o quadro 9:16 é estreito: o que limita é a largura (cabeça ~0,6 m)
    distancia, alvo_z, x = {"aberto": (5.2, 0.72, 0.0), "medio": (2.6, 0.72 * a, alvo_x), "close": (1.75, 0.87 * a, alvo_x)}[plano]
    rnd = random.Random(3)
    for q in range(quadros):
        k = q / max(1, quadros - 1)
        d = distancia * (1 - 0.04 * k)  # empurrão leve: a imagem nunca fica parada
        tx = math.sin(q * 1.9) * tremor * 0.02
        tz = math.cos(q * 2.3) * tremor * 0.02
        cam.location = (x + tx, -d, alvo_z + 0.06 + tz)
        direcao = Vector((x, 0, alvo_z)) - cam.location
        cam.rotation_euler = direcao.to_track_quat("-Z", "Y").to_euler()
        cam.keyframe_insert("location", frame=q)
        cam.keyframe_insert("rotation_euler", frame=q)
    return cam


def na_mao(boneco, ob, lado="D", desvio=(0.0, -0.04, 0.0)):
    """Prende um objeto na mão: ele acompanha o braço em todos os quadros.
    Crie o objeto em qualquer lugar; a posição passa a ser relativa ao ombro (a mão fica em z = -0.38)."""
    piv = boneco.bracos[0 if lado == "E" else 1]
    ob.parent = piv
    ob.matrix_parent_inverse = Matrix.Identity(4)
    ob.location = Vector((0, 0, -0.38)) + Vector(desvio)
    return ob


def chave(ob, quadro, **valores):
    """Atalho para animar um objeto: chave(ob, 12, location=(0, 0, 1), scale=(2, 2, 2))."""
    for prop, valor in valores.items():
        setattr(ob, prop, valor)
        ob.keyframe_insert(prop, frame=quadro)
