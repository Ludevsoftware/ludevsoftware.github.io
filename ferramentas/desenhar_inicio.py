"""As imagens da página do estúdio. Uso: python3 ferramentas/desenhar_inicio.py <pasta do Terra Funda> <pasta do Dona do Look>"""
import sys, runpy, re
from PIL import Image
T, D = sys.argv[1] + "/assets/", sys.argv[2] + "/"
arte = lambda n: Image.open(T + n + ".png").convert("RGBA")
# o mesmo sítio da página do jogo, sem os bichos e sem a Nina: aqui eles se mexem
fonte = open("ferramentas/desenhar_terra_funda.py").read()
pes = re.search(r"pes = \[.*\]\n", fonte).group(0)
quietos = ", ".join(p for p in re.findall(r'\("[a-z_]+", (?:None|\([^)]*\)), \d+, \d+\)', pes) if not re.match(r'\("(cabra|galinha|nina)"', p))
so_cena = fonte.replace(pes, f"pes = [{quietos}]\n").split("# a terra em corte")[0].replace('"img/sitio.png"', '"img/sitio.png"')
sys.argv = ["x", sys.argv[1]]; exec(compile(so_cena, "cena", "exec"), {})
cabra = arte("cabra"); cabra.crop((0, 60, 576, 120)).save("img/cabra.png", optimize=True)
galinha = arte("galinha"); galinha.crop((0, 120, 320, 160)).save("img/galinha.png", optimize=True)
nina = arte("nina"); nina.crop((0, 0, 240, 80)).save("img/nina.png", optimize=True)
Image.open("terra-funda/img/sitio.png").crop((522, 82, 802, 208)).resize((1680, 756), 0).save("img/mundo-terra.png", optimize=True)
# as imagens look-*.webp e cartao.jpg são feitas no projeto do Dona do Look: não refazer aqui
linha = Image.open(D + "app/jogo/abertura/estudio_linha.webp").convert("RGBA"); linha.save("img/ludev.webp", quality=92)
marca = linha.crop((0, 0, 192, 120)); b = marca.crop(marca.getbbox()); q = Image.new("RGBA", (256, 256), "#c8321f"); b = b.resize((220, round(b.height*220/b.width)), Image.LANCZOS); q.alpha_composite(b, (18, (256-b.height)//2)); q.save("img/favicon.png")
