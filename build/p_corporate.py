# 1.10 Iron Corporate: página de suspense, sem vitrine secundária
from lib import *

IG = "https://www.instagram.com/ironweek.floripa/"
IG_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'

body = hero(
    "1.10 · Em breve",
    "Iron <em>Corporate.</em>",
    "Algo novo está sendo preparado. As primeiras novidades serão reveladas no Instagram do Iron Week®. Acompanhe por lá e seja um dos primeiros a saber.",
    "/assets/img/site/andrea-palestra.jpg",
    chips=("Em breve", "@ironweek.floripa"),
    buttons=btn("Acompanhar no Instagram", IG, "primary", IG_ICON, True),
)
write("iron-corporate", page("iron-corporate", "Iron Corporate", "Em breve, novidades do Iron Corporate. Acompanhe no Instagram do Iron Week.",
                             body, "home", "Iron Corporate", og_image="/assets/img/site/andrea-palestra.jpg", sticky=False))
print("ok")
