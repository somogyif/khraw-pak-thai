#!/usr/bin/env python3
"""
Khraw Pak Thai — automatizált oldal-audit.

Futtatás:  python3 tests/audit.py
Kilépési kód: 0 = minden rendben, 1 = van bukott ellenőrzés.

Külső függőség nélkül fut (csak Python standard library).
"""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")

failures = []
passes = 0


def check(name, ok, detail=""):
    global passes
    if ok:
        passes += 1
        print(f"  \033[32m✓\033[0m {name}")
    else:
        failures.append((name, detail))
        print(f"  \033[31m✗\033[0m {name}" + (f" — {detail}" if detail else ""))


def read(rel):
    with open(os.path.join(SITE, rel), encoding="utf-8") as f:
        return f.read()


html = read("index.html")
css = read("styles.css")
js = read("script.js")

# ---------------------------------------------------------------- szerkezet
print("\nSzerkezet")

ids = re.findall(r'id="([^"]+)"', html)
dupes = sorted({i for i in ids if ids.count(i) > 1})
check("nincs duplikált id", not dupes, ", ".join(dupes))

anchors = {a for a in re.findall(r'href="#([^"]+)"', html) if a}
broken = sorted(anchors - set(ids))
check("minden belső horgony létező elemre mutat", not broken, ", ".join(broken))

check("pontosan egy <h1> van", len(re.findall(r"<h1[\s>]", html)) == 1)

# ---------------------------------------------------------------- képek
print("\nKépek")

# a data-full a nagyítóban megnyíló teljes méretű kép — annak is léteznie kell
srcs = (re.findall(r'src="(assets/[^"]+)"', html)
        + re.findall(r'data-full="(assets/[^"]+)"', html))
missing = sorted({s for s in srcs if not os.path.exists(os.path.join(SITE, s))})
check(f"mind a {len(set(srcs))} hivatkozott kép létezik", not missing, ", ".join(missing))

imgs = re.findall(r"<img\b[^>]*>", html)
no_alt = [i for i in imgs if " alt=" not in i]
check(f"mind a {len(imgs)} <img> tagen van alt attribútum", not no_alt, f"{len(no_alt)} hiányzik")

no_lazy = [i for i in imgs if "assets/img/menu/" in i and 'loading="lazy"' not in i]
check("az étlap-bélyegképek lazy-load módban töltenek", not no_lazy, f"{len(no_lazy)} kivétel")

# ---------------------------------------------------------------- SEO / meta
print("\nSEO és meta")

for label, pattern in [
    ("<title> kitöltve", r"<title>[^<]{20,}</title>"),
    ("meta description", r'<meta name="description" content="[^"]{50,}"'),
    ("canonical URL", r'<link rel="canonical"'),
    ("viewport", r'<meta name="viewport"'),
    ("og:title", r'<meta property="og:title"'),
    ("og:image", r'<meta property="og:image"'),
]:
    check(label, re.search(pattern, html) is not None)

blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
types = []
valid = True
for b in blocks:
    try:
        types.append(json.loads(b).get("@type"))
    except json.JSONDecodeError as exc:
        valid = False
        types.append(f"HIBÁS ({exc})")
check("a JSON-LD blokkok érvényes JSON-ok", valid, ", ".join(map(str, types)))
check("van Restaurant strukturált adat", "Restaurant" in types)
check("van FAQPage strukturált adat", "FAQPage" in types)

for f in ("sitemap.xml", "robots.txt"):
    check(f"{f} létezik", os.path.exists(os.path.join(SITE, f)))
try:
    ET.parse(os.path.join(SITE, "sitemap.xml"))
    check("a sitemap.xml jól formált XML", True)
except Exception as exc:  # noqa: BLE001
    check("a sitemap.xml jól formált XML", False, str(exc))

# ---------------------------------------------------------------- tartalom
print("\nTartalom")

phones = set(re.findall(r"tel:\+?\d+", html))
check("egyetlen, egységes telefonszám", len(phones) == 1, ", ".join(phones))

descs_total = len(re.findall(r'<span class="mi-desc"', html))
descs_en = len(re.findall(r'<span class="mi-desc" data-en', html))
check(f"minden étlap-leírás fordítható ({descs_en}/{descs_total})", descs_total == descs_en)

check("megvannak a vélemény-blokk jelölői (automatikus frissítéshez)",
      "REVIEWS:START" in html and "REVIEWS:END" in html)

junk = [w for w in ("lorem", "Weboldal HU", "TODO", "FIXME", "undefined") if w.lower() in html.lower()]
check("nincs placeholder vagy maradék szöveg", not junk, ", ".join(junk))

# ---------------------------------------------------------------- űrlap
print("\nŰrlap")

form = re.search(r'<form[^>]*name="rendezveny".*?</form>', html, re.S)
check("megvan a rendezvény-űrlap", form is not None)
if form:
    f = form.group(0)
    check("Netlify űrlap-felismerés bekapcsolva", 'data-netlify="true"' in f)
    check("rejtett form-name mező", 'name="form-name"' in f)
    check("honeypot spam-védelem", 'name="bot-field"' in f)
    check("kötelező mezők vannak", f.count("required") >= 2)

    # Az angol űrlap generált — a fenti mezőknek ott is meg kell lenniük.
    # A honeypot input egyszer már elveszett, mert a data-en a <label> teljes
    # törzsét lecserélte, és ezt csak a magyar oldalt néző ellenőrzés nem látta.
    _en_path = os.path.join(SITE, "en", "index.html")
    _en_src = open(_en_path, encoding="utf-8").read() if os.path.exists(_en_path) else ""
    _enf = re.search(r"<form\b.*?</form>", _en_src, re.S)
    _enf = _enf.group(0) if _enf else ""
    check("az angol űrlapon is ott a form-name", 'name="form-name"' in _enf)
    check("az angol űrlapon is ott a honeypot", 'name="bot-field"' in _enf)
    check("az angol űrlapon is ott minden mező",
          _enf.count("<input") == f.count("<input"),
          f"angol {_enf.count('<input')} / magyar {f.count('<input')}")

# ---------------------------------------------------------------- biztonság
print("\nBiztonság")

# a teljes verziókövetett tartalmat nézzük, nem csak a három fő fájlt
secret_pat = (r"(api[_-]?key|apikey|secret|passwd|password|private[_-]?key|access[_-]?token)"
              r"\s*[:=]\s*['\"][^'\"]{8,}"
              r"|sk_live_[0-9a-zA-Z]{10,}|AIza[0-9A-Za-z_-]{30,}|ghp_[0-9a-zA-Z]{30,}"
              r"|-----BEGIN [A-Z ]*PRIVATE KEY-----")
# Nincs kivétel — l. a .githooks/pre-commit megjegyzését. A korábbi lista
# (audit.py, CLAUDE.md, pre-commit) elavult, és lyukat hagyott a szkennelésben.
skip = set()
scanned, hits = 0, []
for dirpath, dirnames, filenames in os.walk(ROOT):
    # A .venv a fejlesztői böngésző-függőség; nem a mi kódunk, és a pip saját
    # forrásában szerepelnek a keresett minták. A repóba amúgy sem kerül be.
    dirnames[:] = [d for d in dirnames
                   if d not in {".git", "node_modules", "__pycache__", ".venv", ".pytest_cache"}]
    for fn in filenames:
        full = os.path.join(dirpath, fn)
        rel = os.path.relpath(full, ROOT)
        if rel in skip or os.path.splitext(fn)[1].lower() in {
                ".png", ".jpg", ".jpeg", ".ico", ".webp", ".zip", ".pdf"}:
            continue
        try:
            with open(full, encoding="utf-8") as fh:
                content = fh.read()
        except (UnicodeDecodeError, OSError):
            continue
        scanned += 1
        if re.search(secret_pat, content, re.I):
            hits.append(rel)
check(f"nincs beégetett titok a repóban ({scanned} fájl átvizsgálva)", not hits, ", ".join(hits))
check("a pre-commit ellenőrzés verziókövetett",
      os.path.exists(os.path.join(ROOT, ".githooks", "pre-commit")))
check("van projektszintű szabályfájl (CLAUDE.md)",
      os.path.exists(os.path.join(ROOT, "CLAUDE.md")))

# A hosszú szabályfájlt átugorják. A CLAUDE.md 2026-10-14-én 134 sorra hízott, és
# vissza kellett vágni 95-re; ez az ellenőrzés jelez, mielőtt újra elszalad.
# A szabály rövid marad, az indoklás a MISTAKES.md-ben él.
_rules = open(os.path.join(ROOT, "CLAUDE.md"), encoding="utf-8").read().splitlines()
check("a CLAUDE.md egy képernyő körül marad (max 120 sor)",
      len(_rules) <= 120, f"{len(_rules)} sor")

# Nem minden ügynök olvassa a CLAUDE.md-t. Az AGENTS.md a bevett, eszközfüggetlen
# név — legalább mutasson a valódi szabályokra.
_agents_path = os.path.join(ROOT, "AGENTS.md")
_agents = open(_agents_path, encoding="utf-8").read() if os.path.exists(_agents_path) else ""
check("van AGENTS.md, és a CLAUDE.md-re mutat",
      bool(_agents) and "CLAUDE.md" in _agents,
      "hiányzik" if not _agents else "nem hivatkozik a CLAUDE.md-re")

# A titok-szkennelés kivételei lyukat hagytak: egy CLAUDE.md-be illesztett valódi
# kulcs átment mindkét szűrőn. A kivétel nem térhet vissza csendben.
_hook = open(os.path.join(ROOT, ".githooks", "pre-commit"), encoding="utf-8").read()
check("a titok-szkennelésben nincs fájl-kivétel",
      "skip = set()" in open(__file__, encoding="utf-8").read()
      and "continue ;;" not in _hook,
      "visszakerült egy kivétel")

# A fejlesztői függőség verziója rögzítve: a CI és a helyi futás ugyanazt kapja.
_req = os.path.join(ROOT, "requirements-dev.txt")
check("a fejlesztői függőség verziója rögzített",
      os.path.exists(_req) and re.search(r"^playwright==\d+\.\d+", 
                                         open(_req, encoding="utf-8").read(), re.M) is not None,
      "nincs requirements-dev.txt vagy nincs rögzítve")

# ── fogyasztóvédelmi tájékoztatás ────────────────────────────────────────
print("\nFogyasztóvédelem")

# Az Fgytv. 17/A. § (1a) szerint a békéltető testület székhelyét, telefonos és
# internetes elérhetőségét ÉS levelezési címét a honlapon kell közölni. Mind a
# négy elemnek meg kell lennie, különben a tájékoztatás hiányos.
for _name, _path in (("magyar", os.path.join(SITE, "adatvedelem", "index.html")),
                     ("angol", os.path.join(SITE, "en", "privacy", "index.html"))):
    _t = open(_path, encoding="utf-8").read() if os.path.exists(_path) else ""
    _need = {
        "testület neve": "Budapesti Békéltető Testület",
        "székhely": "Krisztina krt. 99",
        "levelezési cím": "1253 Budapest",
        "telefon": "488 2131",
        "internetes elérhetőség": "bekeltet.bkik.hu",
    }
    _miss = [k for k, v in _need.items() if v not in _t]
    check(f"{_name} jogi oldal: a békéltető testület adatai hiánytalanok",
          not _miss, ", ".join(_miss))

# A tájékoztatásnak a honlapon kell lennie, tehát elérhetőnek is: minden oldal
# láblécéből vezessen rá hivatkozás.
for _f in ("index.html", os.path.join("en", "index.html")):
    _t = open(os.path.join(SITE, _f), encoding="utf-8").read()
    check(f"{_f}: a lábléc a panaszkezelésre is linkel",
          "#panasz-bekelteto" in _t)

# Az angol oldal jogi hivatkozásai az ANGOL tájékoztatóra mutassanak.
_en = open(os.path.join(SITE, "en", "index.html"), encoding="utf-8").read()
check("az angol oldal nem a magyar jogi oldalra linkel",
      'href="/adatvedelem/' not in _en,
      f"{_en.count('href=' + chr(34) + '/adatvedelem/')} hivatkozás")

# Az /en/ alkönyvtárból a relatív útvonal 404. A data-full 48 étlapfotón relatív
# maradt, mert a generátor csak a src és href attribútumokat írta át — minden
# nagyítás törött képet adott. Ez a réteg a forrásból is látja.
_rel = re.findall(r'\s([a-zA-Z0-9-]+)="(?:assets/|favicon\.ico|styles\.css|script\.js)[^"]*"', _en)
check("az angol oldalon nincs relatív képútvonal",
      not _rel, f"{len(_rel)} db: {sorted(set(_rel))}")

# A magyar Wolt-felület angol vendégnek zsákutca.
check("az angol oldal az angol Wolt-felületre linkel",
      "wolt.com/hu/" not in _en, f"{_en.count('wolt.com/hu/')} hivatkozás")

# Magyar tizedesvessző az angol oldalon: a hero "4,2"-je data-en nélkül maradt,
# az italok kiszerelése "(0,33 / 0,5 l)" szintén. Vessző + EGY jegy a minta;
# az angol ezres tagolás ("3,290") három jegyet követ, azt nem érinti.
# Vessző + EGY VAGY KÉT jegy, ha nem követi további számjegy. Az angol ezres
# tagolás ("3,290") mindig pontosan három jegyet követ, azt nem érinti. Az első
# változat csak egy jegyet nézett, ezért a "(0,33 l / 0,75 l)" átcsúszott rajta.
_vesszo = [m.group(0) for m in re.finditer(r'\d,\d{1,2}(?!\d)', re.sub(r'<[^>]+>', ' ', _en))]
check("az angol oldalon nincs magyar tizedesvessző",
      not _vesszo, f"{len(_vesszo)} db: {sorted(set(_vesszo))}")

# Magyarul fordítva: a tizedesjel vessző.
_pont = [m.group(0) for m in re.finditer(r'\(\d+\.\d+[^)]*l\)', html)]
check("a magyar oldalon a kiszerelés tizedesjele vessző",
      not _pont, f"{len(_pont)} db: {_pont}")

# Az ezres tagolásban nem törő szóköz kell: sima szóközzel a "4 490" telefonon
# két sorra esett, és a vendég "4"-et meg "490"-et látott.
# Minden árat hordozó osztály, nem csak a mi-price. Az első változat azt az
# egyet nézte, és zöldet mutatott, miközben 27 ár a v-price / dish-price /
# daily-price elemekben továbbra is sima szóközzel állt, tehát telefonon a szám
# közepén tört. A szűk ellenőrzés rosszabb a hiányzónál: magabiztosságot ad.
_ARELEMEK = ("mi-price", "v-price", "dish-price", "daily-price")
_sima = []
for _cls in _ARELEMEK:
    for _m in re.finditer(r'class="' + _cls + r'"[^>]*>(.*?)</span>', html, re.S):
        _t = re.sub(r"<[^>]+>", "", _m.group(1))
        if re.search(r"\d \d{3}", _t):
            _sima.append(f"{_cls}: {_t.strip()}")
# Az árak egy része a data-en attribútum ÉRTÉKÉBEN is ott van (pl. "from 1 790"),
# ami az angol oldalra kerül ki. Az elemtartalom vizsgálata azt nem látja.
# A vesszős tagolás is hiba itt: az angol oldalon ettől kétféle ezres elválasztó
# állna egymás mellett (a kártyákon 3,590 Ft, az étlapsorokban 3 590), és a
# kontinentális olvasó a „3,590”-et 3,59-nek is értheti. 2026-12-25-ig négy kártya
# és egy leírás így állt.
# A telefonszám nem ár: a „+36 70 616 8263” beleillik az ezres mintába.
_TEL = re.compile(r"\+36[\d  /-]+")
for _m in re.finditer(r'data-en="([^"]*)"', html):
    _v = _TEL.sub(" ", _m.group(1))
    if re.search(r"\d \d{3}", _v):
        _sima.append(f"data-en: {_v[:50]}")
    if re.search(r"\d,\d{3}", _v):
        _sima.append(f"data-en (vessző): {_v[:50]}")
check("az árak ezres tagolása nem törő szóköz",
      not _sima, f"{len(_sima)} hely, pl. {_sima[0] if _sima else ''}")

# Ár nélküli menüelem. 2026-12-25-én két Cordon Bleu változat kikerült a
# kínálatból, és a törlésük után a csoport kerete, fotója és leírása ott maradt
# NULLA tétellel és nulla árral: a vendég egy ár nélküli ételfotót látott volna.
# A HTML érvényes maradt, tehát semmi nem bukott el tőle — pontosan az a néma
# romlás, amit a 9. szabály tilt. Egy árat minden menüelemnek hordoznia kell.
_ures = []
for _m in re.finditer(r'<div class="mi-group">(.*?)</div>\s*</div>', html, re.S):
    if "price" not in _m.group(1):
        _nev = re.search(r'alt="([^"]*)"', _m.group(1))
        _ures.append(f"mi-group: {_nev.group(1) if _nev else '?'}")
for _m in re.finditer(r'<div class="mi">(?:(?!<div class="mi).)*?</div>\s*(?=<div class="mi|</div>)', html, re.S):
    if "price" not in _m.group(0) and "mi-name" in _m.group(0):
        _nev = re.search(r'class="mi-name"[^>]*>([^<]*)', _m.group(0))
        _ures.append(f"mi: {_nev.group(1) if _nev else '?'}")
check("minden menüelemnek van ára", not _ures, f"{len(_ures)} db: {_ures[:3]}")

# Elavult ár a fordításban. 2026-12-25-én az 55 ár frissítésekor az elemek SZÖVEGÉT
# írtam át, a data-en attribútumban álló angol árakat nem. Három főoldali kártyán a
# magyar oldal 3 590 / 5 510 / 3 750 Ft-ot mutatott, az angol ugyanott 3,290 / 5,310 /
# 3,550-et — és így ment ki élesbe. A vendég nyelvétől függött, mennyit mondtunk neki
# egy ételért; ez az Fttv. szerinti megtévesztő tájékoztatás határa. Egyik meglévő
# ellenőrzés sem nézte: a formátumot mérték (nem törő szóköz), az ÉRTÉKET nem.
_NEM_AR = {"2023", "2026", "1068", "1024", "2024", "2025"}
def _arak(_t):
    _t = re.sub(r"<[^>]+>", "", _t)
    _t = _t.replace("&nbsp;", " ").replace("\xa0", " ")
    _t = re.sub(r"\+36[\d  /-]+", " ", _t)   # telefonszám: nem ár
    return [re.sub(r"[  ,.]", "", _x) for _x in re.findall(r"\d[\d  ,.]*\d|\d", _t)
            if len(re.sub(r"[  ,.]", "", _x)) >= 3 and re.sub(r"[  ,.]", "", _x) not in _NEM_AR]
_elter = []
for _m in re.finditer(r'<(\w+)[^>]*\bdata-en="([^"]*)"[^>]*>(.*?)</\1>', html, re.S):
    _hu, _en = _arak(_m.group(3)), _arak(_m.group(2))
    if _hu != _en:
        _elter.append(f"HU {_hu} ≠ EN {_en}")
check("a fordításban ugyanaz az ár áll, mint a magyar szövegben",
      not _elter, f"{len(_elter)} db: {_elter[:3]}")

# A csoport neve csak a kép alt-jában él. 2026-12-25-én a galuskából kétváltozatos
# csoport lett, és a két sor neve „Hagyományos” és „Sajtos” maradt: a vendég két
# jelzőt látott ár mellett, de sehol nem állt, hogy galuskáról van szó. A név ott
# volt a kép alt-jában — amit a látó vendég nem olvas. Megint néma romlás: a HTML
# ép, az ár megvan, mégis azonosíthatatlan a tétel. Kell, hogy a csoport nevének
# legalább egy szótöve megjelenjen a LÁTHATÓ szövegben (változatnevek vagy leírás).
def _tovek(_sz):
    return {_w[:5].lower() for _w in re.findall(r"[^\W\d_]+", _sz, re.U) if len(_w) > 3}
_nevtelen = []
for _m in re.finditer(r'<div class="mi-group">(.*?)</div>\s*</div>', html, re.S):
    _b = _m.group(1)
    _alt = re.search(r'alt="([^"]*)"', _b)
    if not _alt:
        continue
    _lathato = " ".join(re.findall(r'class="v-name"[^>]*>([^<]*)', _b)) + " " + \
               " ".join(re.findall(r'class="mi-gdesc"[^>]*>([^<]*)', _b))
    _lt = _lathato.lower()
    if not any(_t in _lt for _t in _tovek(_alt.group(1))):
        _nevtelen.append(_alt.group(1))
check("a menücsoport neve a látható szövegben is szerepel, nem csak a kép alt-jában",
      not _nevtelen, f"{len(_nevtelen)} db: {_nevtelen}")

# A navigáció a saját oldalát hazudta. 2026-12-25-ig a menü első három eleme
# „Történetünk → Thai SELECT → Napi menü” sorrendben állt, az oldalon viszont
# fordítva jönnek. Aki a harmadikra kattintott, fölfelé ugrott — a navigáció
# térképnek látszott, és nem az volt. Mindhárom példányban (fő menü, mobil menü,
# lábléc) ugyanaz a sorrend élt, tehát egy helyen rontva háromszor hazudott.
_nav_veg = html.find("</nav>")
_nav = [m.group(1) for m in re.finditer(r'<a[^>]*href="#([a-z-]+)"', html[:_nav_veg])]
_szek = [m.group(1) for m in re.finditer(r'<section[^>]*\bid="([a-z-]+)"', html)]
_nav_sz = [x for x in _nav if x in _szek]
_szek_n = [x for x in _szek if x in _nav]
check("a navigáció sorrendje követi az oldalét",
      _nav_sz == _szek_n, f"nav: {_nav_sz} ≠ oldal: {_szek_n}")

# Az Akismet az űrlap teljes tartalmát látja — adatfeldolgozóként nevesíteni kell.
for _name, _path in (("magyar", os.path.join(SITE, "adatvedelem", "index.html")),
                     ("angol", os.path.join(SITE, "en", "privacy", "index.html"))):
    _t = open(_path, encoding="utf-8").read() if os.path.exists(_path) else ""
    check(f"{_name} jogi oldal: az Akismet adatfeldolgozóként szerepel", "Akismet" in _t)

# ── kétnyelvűség ──────────────────────────────────────────────────────────
print("\nKétnyelvűség")
en_path = os.path.join(ROOT, "site", "en", "index.html")
check("létezik az angol oldal (/en/)", os.path.exists(en_path))
if os.path.exists(en_path):
    en = open(en_path, encoding="utf-8").read()
    hu = read("index.html")
    for name, page, canon in (("magyar", hu, "https://khrawpakthai.com/"),
                              ("angol", en, "https://khrawpakthai.com/en/")):
        alts = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', page)
        langs = {a[0] for a in alts}
        check(f"{name} oldal: hreflang hu+en+x-default",
              langs == {"hu", "en", "x-default"}, str(langs))
        check(f"{name} oldal: saját canonical",
              f'rel="canonical" href="{canon}"' in page)
    check("az angol oldal lang=en", '<html lang="en">' in en)
    check("az angol oldal generált (nem kézzel írt)", "GENERÁLT FÁJL" in en)
    check("az angol oldalon nem maradt fordítatlan data-en",
          not re.search(r'\sdata-en(?:-[a-z-]+)?="', en),
          f"{len(re.findall(chr(92)+'sdata-en', en))} maradék")

    # A generátor regexe a *legelső* záró taggel fejezi be az elem törzsét, ezért egy
    # azonos nevű beágyazott elem lógó záró taget hagyna a kimenetben. Ma nincs ilyen
    # elem; ez az ellenőrzés gondoskodik róla, hogy ne is kerüljön be észrevétlenül.
    nested = []
    for m in re.finditer(r'<(?P<tag>[a-zA-Z0-9]+)[^>]*?\sdata-en="[^"]*"[^>]*>(?P<body>.*?)</(?P=tag)>',
                         html, re.S):
        if re.search(r"<" + m.group("tag") + r"[\s>]", m.group("body")):
            nested.append(m.group("tag") + ": " + m.group(0)[:60].replace("\n", " "))
    check("nincs azonos nevű beágyazott elem data-en attribútumon belül",
          not nested, "; ".join(nested[:3]))

    # A data-en az elem TELJES törzsét lecseréli, tehát minden benne lévő elem
    # elveszik, hacsak a fordítás vissza nem hozza. Szövegnél ez rendben van,
    # egy <input>-nál viszont némán megszűnik a mező.
    # Az <a> is a listán van: az adatvédelmi tájékoztató linkje egyszer már némán
    # eltűnt, és az jogi tájékoztatási kötelezettség. Naiv szövegkereséssel nem
    # megy — az "a" betű minden angol mondatban szerepel —, ezért a fordításban
    # magát a NYITÓTAGET keressük, escape-elve vagy nyersen.
    _functional = ("input", "select", "textarea", "button", "iframe", "img", "form", "a")
    swallowed = []
    for m in re.finditer(r'<(?P<tag>[a-zA-Z0-9]+)[^>]*?\sdata-en="(?P<en>[^"]*)"[^>]*>'
                         r'(?P<body>.*?)</(?P=tag)>', html, re.S):
        _en_val = m.group("en")
        for f_ in _functional:
            if not re.search(r"<" + f_ + r"[\s>/]", m.group("body")):
                continue
            # a fordítás hozza-e vissza ugyanazt a tagot?
            if re.search(r"(?:&lt;|<)" + f_ + r"(?:[\s>/]|&gt;|&[^;]*;)", _en_val):
                continue
            swallowed.append(f"<{m.group('tag')}> elnyeli: <{f_}>")
            break
    check("a data-en nem nyel el funkcionális elemet", not swallowed, "; ".join(swallowed[:3]))


    # Ha a generátor mégis elrontaná a szerkezetet, a lógó tag itt bukik ki:
    _tags = ("div", "section", "span", "p", "li", "ul", "blockquote", "article",
             "main", "footer", "header", "nav", "form", "label", "button", "cite",
             "h1", "h2", "h3", "h4", "em", "strong", "small", "a")
    unbalanced = [f"{t}: {o}/{c}" for t in _tags
                  for o, c in [(len(re.findall(r"<" + t + r"(?=[\s>])", en)),
                                len(re.findall(r"</" + t + r"\s*>", en)))]
                  if o != c]
    check("az angol oldal tagjei kiegyensúlyozottak", not unbalanced, "; ".join(unbalanced))

    # A data-en csak az elemek szövegét fordítja. Az alt és aria-label attribútumban
    # álló magyar szöveg enélkül bennmaradna az angol oldalon — egy képernyőolvasó
    # magyarul mondaná fel az egész képréteget. Ezért mindegyikhez kell data-en-*.
    _huchars = re.compile(r"[őűáéíóúöüÁÉÍÓÚÖÜŐŰ]")
    missing = []
    for tag in re.findall(r"<[a-zA-Z0-9]+[^>]*>", html):
        # A nyelvváltó címkéje szándékosan kétnyelvű („Váltás angolra / Switch to
        # English"), hiszen épp annak szól, aki a másik nyelvet keresi.
        if 'class="lang-toggle"' in tag:
            continue
        for attr in ("alt", "aria-label"):
            m = re.search(r'(?<!-)\b' + attr + r'="([^"]*)"', tag)
            if not m or not m.group(1).strip():
                continue
            if _huchars.search(m.group(1)) and f'data-en-{attr}="' not in tag:
                missing.append(f"{attr}={m.group(1)[:38]}")
    check("minden magyar alt/aria-label kapott data-en-* fordítást",
          not missing, "; ".join(missing[:3]) + (f" (+{len(missing)-3})" if len(missing) > 3 else ""))

check("nincs npm függőség (nincs package.json)",
      not os.path.exists(os.path.join(ROOT, "package.json")))
check("nincs eval() vagy document.write()",
      not re.search(r"\beval\(|document\.write\(", js))

# a nyelvváltó nem szúrhat be nyers markupot — csak szűrve
# A futásidejű fordítás megszűnt, ezért innerHTML-re egyáltalán nincs szükség.
# Ez a legerősebb forma: ha nincs értékadás, nincs mibe HTML-t injektálni.
check("nincs innerHTML értékadás a script.js-ben",
      not re.search(r"\.innerHTML\s*=", js),
      ", ".join(re.findall(r"(\w+)\.innerHTML\s*=", js)))

# ------------------------------------------------------- akadálymentesség
# Mindegyik ellenőrzés egy-egy megerősített találat a 2026-09-05-i ügynök-sweepből.
# Amit egy sweep egyszer megtalált, azt utána ingyen találja meg egy teszt.
print("\nAkadálymentesség")

_PAGES = {
    "index.html": html,
    "en/index.html": read("en/index.html"),
    "adatvedelem/index.html": read("adatvedelem/index.html"),
    "en/privacy/index.html": read("en/privacy/index.html"),
    "404.html": read("404.html"),
}

# A két főoldalon nem volt <main> és nem volt ugrólink: aki billentyűzettel
# érkezett, minden aloldalon végigtabolta a fejlécet, mielőtt a tartalomhoz ért.
_no_main = [n for n, t in _PAGES.items() if len(re.findall(r"<main[\s>]", t)) != 1]
check("mindegyik oldalon pontosan egy <main> van", not _no_main, ", ".join(_no_main))

# Ugrólink ott kell, ahol a <main> előtt fejléc áll — a 404 oldalon nincs mit átugrani.
_needs_skip = {n: t for n, t in _PAGES.items()
               if re.search(r"<header[\s>].*?<main[\s>]", t, re.S)}
_no_skip = [n for n, t in _needs_skip.items()
            if not re.search(r'class="skip-link"[^>]*href="#([^"]+)"', t)
            or re.search(r'class="skip-link"[^>]*href="#([^"]+)"', t).group(1)
            not in re.findall(r'id="([^"]+)"', t)]
check(f"a fejléces {len(_needs_skip)} oldalon van működő ugrólink", not _no_skip, ", ".join(_no_skip))

# A címsorszint nem ugorhat: a h1 után négy h3 állt, h2 nélkül.
_skips = []
for _n, _t in _PAGES.items():
    _lv = [int(m) for m in re.findall(r"<h([1-6])[\s>]", _t)]
    for _a, _b in zip(_lv, _lv[1:]):
        if _b > _a + 1:
            _skips.append(f"{_n}: h{_a} → h{_b}")
check("a címsorszintek nem ugranak át szintet", not _skips, "; ".join(_skips[:3]))

# A fülsor tab szerepet hirdetett, de egyetlen ARIA-kötelezettséget sem
# teljesített: nem volt aria-selected, nem volt tabpanel, nem volt aria-controls.
for _n, _t in (("index.html", html), ("en/index.html", _PAGES["en/index.html"])):
    _tabs = re.findall(r"<button[^>]*role=\"tab\"[^>]*>", _t)
    _ids = set(re.findall(r'id="([^"]+)"', _t))
    _bad = []
    for _tag in _tabs:
        if "aria-selected=" not in _tag:
            _bad.append("nincs aria-selected")
            continue
        _c = re.search(r'aria-controls="([^"]+)"', _tag)
        if not _c:
            _bad.append("nincs aria-controls")
        elif _c.group(1) not in _ids:
            _bad.append(f"aria-controls={_c.group(1)} nem létezik")
    _sel = [t for t in _tabs if 'aria-selected="true"' in t]
    check(f"{_n}: mind az {len(_tabs)} fül teljes ARIA-t kapott", _tabs and not _bad,
          "; ".join(_bad[:3]))
    check(f"{_n}: pontosan egy fül van kiválasztva", len(_sel) == 1, f"{len(_sel)} db")
    check(f"{_n}: minden fülhöz tartozik tabpanel",
          len(re.findall(r'role="tabpanel"', _t)) == len(_tabs),
          f"{len(re.findall(chr(114)+'ole=' + chr(34) + 'tabpanel' + chr(34), _t))} panel / {len(_tabs)} fül")

# Tizenegy animált/áttűnő szabály futott azoknál is, akik kevesebb mozgást kérnek.
_anim = len(re.findall(r"\b(?:animation|transition)\s*:", css))
check(f"a {_anim} animált szabályhoz van prefers-reduced-motion kivétel",
      "prefers-reduced-motion" in css)

# ---------------------------------------------------------- magyar tipográfia
print("\nMagyar szöveg")

# A tér neve „Hősök tere”, tehát a ragos alak „Hősök terére” — a „Hősök térre”
# két különböző szót kever. Három helyen állt így.
_ragok = re.findall(r"Hősök tér(?:re|en|ről|hez|nél|ig)\b", html)
check("a Hősök tere helyesen ragozódik", not _ragok, ", ".join(sorted(set(_ragok))))

# A magyar gondolatjel a nagykötőjel (–). Négy mondatban hosszú kötőjel (—) állt,
# egy mondaton belül a kettő keverve. Az árlistában a — „nincs ilyen méret”, az marad.
_hu_text = re.sub(r'data-en(?:-[a-z-]+)?="[^"]*"', "", html)
_hu_text = re.sub(r"<!--.*?-->", "", _hu_text, flags=re.S)
_hu_text = re.sub(r'<span class="mi-price">.*?</span>', "", _hu_text, flags=re.S)
check("a magyar szövegben egyféle gondolatjel van (–)", "—" not in _hu_text,
      f"{_hu_text.count(chr(8212))} hosszú kötőjel")

# ------------------------------------------------------------ tényegyezőség
print("\nTények egyezősége")

# Az oldalon 73, az llms.txt-ben 76 vélemény állt. Egy szám, három helyen.
_counts = set()
for _t in (html, _PAGES["en/index.html"], read("llms.txt")):
    _counts |= {int(m) for m in re.findall(r"(\d+)\s*(?:Google-vélemény|Google reviews|reviews)", _t)}
check("a vélemények száma mindenhol ugyanaz", len(_counts) <= 1,
      ", ".join(map(str, sorted(_counts))))

# Az impresszum a cégjegyzékszám mellett a bejegyző bíróságot is közli.
check("az impresszumban ott a cégjegyzékbe bejegyző bíróság",
      "Cégbírósága" in html and "Registry Court" in _PAGES["en/index.html"])


# ---------------------------------------------------------------- kód
print("\nDokumentáció")
# Kétszer fordult elő, hogy a dokumentumok a kód mögött maradtak — ezért ellenőrzi a CI.
DOCS = ["README.md", "CASE-STUDY.md", "PROJECT-OVERVIEW.md", "PROJEKT-OSSZEFOGLALO.md"]
docs_text = {d: open(os.path.join(ROOT, d), encoding="utf-8").read()
             for d in DOCS if os.path.exists(os.path.join(ROOT, d))}


# ne hivatkozzanak törölt dolgokra
index_html = read("index.html")
script_js = read("script.js")
gone = {
    "update-reviews.py": not os.path.exists(os.path.join(ROOT, "scripts", "update-reviews.py")),
    "AggregateRating": "AggregateRating" not in index_html,
    "ReserveAction": "ReserveAction" not in index_html,
    # A szűrő és a futásidejű nyelvváltó 2026-08-30-án megszűnt. Három dokumentum
    # még napokig úgy írta le a projektet, mintha meglennének.
    "sanitiz": "sanitize" not in script_js,
    "sanitis": "sanitize" not in script_js,
    "localStorage": "localStorage" not in script_js,
}
for name, removed_from_code in gone.items():
    if not removed_from_code:
        continue
    mentions = [d for d, t in docs_text.items()
                if name in t and not any(
                    w in t[max(0, t.find(name) - 260):t.find(name) + 260].lower()
                    # a mondat mondja meg, hogy már nincs — magyarul vagy angolul
                    for w in ("eltávolít", "kikerült", "megszűnt", "törölt", "removed",
                              "used to", "no longer", "silently ate", "was built and"))]
    check(f"nincs elavult hivatkozás erre: {name}", not mentions, ", ".join(mentions))

# Egy tesztfájl, amit egyetlen dokumentum sem említ, olyan teszt, amit senki nem futtat.
# A render-check.py három dokumentumból hiányzott, miközben ő fogja a legtöbb hibát.
readme = docs_text.get("README.md", "")
undocumented = [f for f in sorted(os.listdir(os.path.join(ROOT, "tests")))
                if f.endswith((".py", ".sh")) and f not in readme]
check("a README minden tesztfájlt említ", not undocumented, ", ".join(undocumented))

# Az oldal Claude Code-dal készült, emberi irányítással. A "hand-coded" állítás
# valótlan, és ellentmond a dokumentumok saját záró bekezdésének. Egyszer már
# kikerült, aztán visszakúszott — ezért ellenőrzés, nem emlékezet. L. MISTAKES.md.
_false_claim = re.compile(
    r"hand-?\s?cod|kézzel\s+írt\s+(kód|html|css)|hand-?written\s+(html|css|js|code|site)",
    re.I)
_claims = []
for _f in sorted(f for f in os.listdir(ROOT) if f.endswith(".md")):
    _t = open(os.path.join(ROOT, _f), encoding="utf-8").read()
    # a MISTAKES.md maga rögzíti a hibát, ezért benne szerepelhet
    if _f == "MISTAKES.md":
        continue
    for _m in _false_claim.finditer(_t):
        # A kifejezett tagadás ("not hand-coded", "nem kézzel írt") nem állítás,
        # hanem éppen a helyreigazítása — azt nem tiltjuk.
        _before = _t[max(0, _m.start() - 40):_m.start()].lower()
        if any(w in _before for w in ("not ", "never ", "nem ", "sosem ", "isn't ", "is not ")):
            continue
        _claims.append(f"{_f}: „{_m.group(0)}”")
        break
check("egyik dokumentum sem állítja, hogy kézzel írt kód", not _claims, "; ".join(_claims))

print("\nKód")

check("a CSS zárójelei kiegyensúlyozottak", css.count("{") == css.count("}"),
      f"{css.count('{')} nyitó / {css.count('}')} záró")
for name, src in (("index.html", html), ("script.js", js)):
    check(f"{name} nem üres", len(src) > 500)

# a dokumentumokban leírt ellenőrzésszám csak a végén hasonlítható a valódihoz
_total = passes + len(failures) + 1          # +1: ez az ellenőrzés maga
# A CLAUDE.md hetekig „55 ellenőrzést” írt, miközben 60 futott — a szabályfájl
# ugyanúgy elavulhat, mint a többi dokumentum, ezért ő is a kapun belülre kerül.
_counted = dict(docs_text)
_counted["CLAUDE.md"] = open(os.path.join(ROOT, "CLAUDE.md"), encoding="utf-8").read()
_stale = []
for _d, _t in _counted.items():
    _nums = [int(m.group(1)) for m in
             re.finditer(r"\b(\d+)\s+(?:automated checks|checks|automatizált ellenőrzés|ellenőrzés)", _t)]
    if _nums and _total not in _nums:
        _stale.append(f"{_d} ({', '.join(map(str, _nums))} ≠ {_total})")
check("a dokumentumok a valódi ellenőrzésszámot írják", not _stale, "; ".join(_stale))

# ---------------------------------------------------------------- összegzés
print("\n" + "─" * 52)
if failures:
    print(f"\033[31mBUKOTT: {len(failures)}\033[0m  |  sikeres: {passes}")
    for name, detail in failures:
        print(f"  • {name}" + (f" — {detail}" if detail else ""))
    sys.exit(1)

print(f"\033[32mMinden ellenőrzés sikeres ({passes} db)\033[0m")
sys.exit(0)
