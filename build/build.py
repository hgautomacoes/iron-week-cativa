import importlib
from lib import write
MODS = ["p_como","p_oceano","p_metodo","p_ferramentas","p_365","p_pessoas","p_edicoes","p_patro","p_comunidade"]
pages = {}
for m in MODS: pages.update(importlib.import_module(m).build())
for slug, h in pages.items(): write(slug, h)
print(len(pages), "páginas")
