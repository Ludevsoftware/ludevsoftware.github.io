"""Monta as imagens da página com a arte do jogo. Uso: python3 desenhar.py <pasta do jogo>"""
import sys, random
from PIL import Image, ImageDraw
A = sys.argv[1] + "/assets/"
arte = lambda nome: Image.open(A + nome + ".png").convert("RGBA")

# o sítio no fim da tarde: 1000x216, para mostrar em 2x ou 3x
L, H, CHAO = 1000, 216, 160
im = Image.new("RGBA", (L, H)); ceu = arte("abertura_ceu"); ceu = ceu.crop(ceu.getbbox()); base = ceu.getpixel((0, ceu.height-1))
ImageDraw.Draw(im).rectangle((0, 0, L, H), fill=base)
im.paste(ceu.crop((0, 0, 8, ceu.height)).resize((L, ceu.height), 0), (0, 0)); im.alpha_composite(ceu.crop((230, 0, 400, ceu.height)), (590, 0))
for camada, sobe in (("abertura_serra", 22), ("abertura_mata", 22)):
    c = arte(camada); caixa = c.getbbox(); c = c.crop((0, caixa[1], 800, caixa[3]))
    for x in (0, 800): im.alpha_composite(c.crop((0, 0, min(800, L-x), c.height)), (x, CHAO+2-c.height))
d = ImageDraw.Draw(im); random.seed(3)
d.rectangle((0, CHAO, L, H), fill="#c98a58"); d.rectangle((0, CHAO, L, CHAO), fill="#e8b478")
for _ in range(420):
    x, y = random.randrange(L), random.randrange(CHAO+3, H); d.line((x, y, x+random.randrange(1, 6), y), fill=random.choice(("#b87a4c", "#d99c68", "#a96c44")))
pes = [("caatinga_umbuzeiro_velho", (0, 0, 176, 128), 100, 176), ("casa_avo", None, 335, 180), ("cisterna", (0, 0, 80, 96), 505, 182), ("caatinga_juazeiro", (0, 0, 144, 124), 760, 178), ("cabra", (0, 0, 72, 60), 655, 200), ("cabra", (144, 120, 216, 180), 850, 203), ("galinha", (0, 0, 40, 40), 440, 204), ("galinha", (120, 160, 160, 200), 470, 210), ("galinha", (40, 0, 80, 40), 290, 206), ("nina", (0, 0, 80, 80), 560, 206)]
for nome, corte, x, pe in pes:
    s = arte(nome); s = s.crop(corte) if corte else s; caixa = s.getbbox(); s = s.crop(caixa)
    sombra = Image.new("RGBA", im.size); ImageDraw.Draw(sombra).ellipse((x-s.width*0.42, pe-3, x+s.width*0.42, pe+3), fill=(90, 48, 44, 90)); im.alpha_composite(sombra); im.alpha_composite(s, (x-s.width//2, pe-s.height+1))
im.convert("RGB").save("img/sitio.png", optimize=True)

# a terra em corte: 512x320, emenda dos lados; de cima para baixo ela fica escura
t = Image.new("RGB", (512, 320)); d = ImageDraw.Draw(t); faixas = ("#a96c44", "#7c4836", "#5c3230", "#40232a", "#2a1822"); beira = [random.randrange(-2, 3) for _ in range(64)]
for i, cor in enumerate(faixas):
    for k in range(64):
        y = (0 if i == 0 else i*64+beira[(k+i*17) % 64]*2); d.rectangle((k*8, y, k*8+7, 320), fill=cor)
for _ in range(150):
    x, y = random.randrange(512), random.randrange(12, 312); i = min(4, y//64); w = random.randrange(3, 12)
    claro, escuro = (("#c08458", "#8c563c"), ("#96604a", "#603430"), ("#74443c", "#442428"), ("#583438", "#2e1a22"), ("#3e2632", "#1c101a"))[i]
    d.rectangle((x, y, x+w, y+max(1, w//3)), fill=escuro); d.rectangle((x, y, x+w-1, y+max(0, w//3-1)), fill=claro)
t.save("img/terra.png", optimize=True)

for k in range(4): arte("alagada_agua").crop((k*128, 0, k*128+128, 128)).save(f"img/agua{k+1}.png", optimize=True)
for nome, fonte, corte in (("plantar", "icones_milho", (164, 0, 252, 88)), ("vizinhos", "zefa", (0, 0, 80, 80)), ("bichos", "cabra", (0, 0, 72, 60))):
    s = arte(fonte).crop(corte); s.crop(s.getbbox()).save(f"img/{nome}.png")

# a marca: o broto com folhas em forma de < e >
m = Image.new("RGBA", (18, 14)); d = ImageDraw.Draw(m); LINHAS = ((4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (7, 3), (5, 4), (3, 4), (0, 5)); F = ("#3f9a4c", "#8ed45c", "#d8f490")
g = Image.new("RGBA", (28, 16)); d = ImageDraw.Draw(g)
for i, (dentro, largo) in enumerate(LINHAS):
    for lado in (1, -1):
        x = 14+dentro if lado > 0 else 14-dentro-largo
        d.rectangle((x, i+1, x+largo-1, i+1), fill=F[1]); d.point((x+largo-1 if lado > 0 else x, i+1), fill=F[2] if i < 5 else F[0])
d.rectangle((13, 9, 13, 15), fill=F[1]); d.rectangle((14, 9, 14, 15), fill=F[0])
g.save("img/marca.png"); q = Image.new("RGBA", (32, 32), "#100c18"); q.alpha_composite(g, (2, 8)); q.resize((192, 192), 0).save("img/favicon.png")
# para quando alguém manda o link
c = Image.open("img/sitio.png").crop((250, 0, 730, 216)); c = c.resize((1440, 648), 0).crop((120, 9, 1320, 639)); c.save("img/cartao.png", optimize=True)
