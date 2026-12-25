# Hibanapló

Mi ment félre, mi volt a gyökérok, és mi akadályozza meg, hogy megismétlődjön.
**Legújabb felül.** Ha ugyanaz a minta többször előjön, egysoros szabállyá
desztilláljuk a `CLAUDE.md`-be — ez a napló őrzi meg, *miért* született a szabály.

Nem minden bosszúság kerül ide. Ide az kerül, ami **némán** romlott el, vagy
ami **másodszor** fordult elő.

---

## 2026-12-25 — Egy `git add -A` behúzta Ferenc magáncímét a publikus repóba

**Mi történt.** Az angol szövegjavítások commitolásakor `git add -A`-t futtattam.
Három szándékosan követetlen munkafájl került be vele, köztük a GitHub-nak szóló
adattörlési kérelem — Ferenc nevével és magáncímével. A repó publikus.

**Mi NEM történt.** Semmi nem került ki. Mérve: `origin/main` a reggeli `ce1c649`-en
állt, a hat commit lokális volt, és a három fájl **nulla kiküldött commitban**
szerepelt. A push előtti kötelező mérés találta meg — pontosan arra való.

**Miért nem fogta a kapu.** A pre-commit hook titkokat keres (kulcs, token, privát
kulcs). Ez nem titok, hanem **személyes adat**. A hook mintái közül egyik sem
illeszkedik egy e-mail-címre, és a `git add -A` nem kérdez.

**A gyökér-ok.** Kényelemből írtam `-A`-t ahelyett, hogy felsoroltam volna a
fájlokat. Ahol a repó publikus, a „mindent hozzáad" parancs alapértelmezésben
veszélyes, nem kényelmes.

**Ami megakadályozza — két réteg.**
1. `.gitignore`: a három fájl meg sem jelenik a `git status`-ban, tehát `-A` sem
   húzza be. Igazolva.
2. A hook új, **fehérlistás** e-mail-ellenőrzése: ami nincs a listán (céges,
   hatósági és noreply-címek), az megállítja a commitot. `git add -f`-fel
   igazolva: megnevezi mindkét magáncímet és leáll. Szándékosan fehérlista —
   feketelistához magába a hookba kellene írni a védendő címeket, amivel a hook
   maga szivárogtatna, és minden új cím átcsúszna rajta.

**A történet.** A hat lokális commitot `git filter-branch --index-filter`-rel
írtam át, teljes mentés után (`../khraw-pak-thai-backup-2026-12-25-elott.bundle`,
`git bundle verify`-val ellenőrizve). A fájlok a munkafában megmaradtak, változatlan
tartalommal — a sorszámuk (116 / 301 / 134) ellenőrizve.

---

## 2026-12-25 — Az ár a magyar szövegben frissült, a fordításban nem

**Mi történt.** Az 55 ár frissítésekor az elemek szövegét írtam át. A főoldali
ételkártyákon az angol ár nem a szövegben van, hanem a `data-en` attribútumban — és
azokhoz nem nyúltam. Három kártya úgy ment ki élesbe, hogy a magyar oldal 3 590 /
5 510 / 3 750 Ft-ot mutatott, az angol ugyanazokra az ételekre 3 290 / 5 310 /
3 550-et. Amit a vendégnek az étel áráról mondtunk, attól függött, melyik nyelven
olvasta.

**Miért nem bukott el semmi.** Volt ellenőrzés a `data-en`-ben álló árakra — de a
*formátumukat* mérte (ezres tagolás nem törő szóközzel), az *értéküket* soha. A
formátum végig helyes volt. Pont az a néma romlás, amit a 9. szabály tilt, és
fogyasztóvédelmi kockázat is: a Fttv. szerint az ár megtévesztő tájékoztatás tárgya.

**A gyökér-ok.** Az ár két helyen él ugyanarról a tételről, és a szerkesztés az
egyiket célozta. Ahol egy adat duplán szerepel, ott az egyezésüket kell mérni, nem
külön-külön a helyességüket.

**Ami megakadályozza.** Új ellenőrzés: minden `data-en` számait összeveti annak az
elemnek a számaival, amit fordít. Szándékos regresszióval igazolva — a régi 3 290
visszatéve az audit megnevezi és elbukik.

---

## 2026-12-25 — A tétel neve csak a kép alt-jában maradt meg

**Mi történt.** A galuskából kétváltozatos csoport lett (hagyományos és sajtos). A
két sor neve „Hagyományos" és „Sajtos" lett — a „galuska" szó sehol nem jelent meg a
látható szövegben. A csoport neve ott volt a kép `alt`-jában, amit a látó vendég nem
olvas. Két jelző állt két ár mellett, étel nélkül.

**Miért nem bukott el semmi.** A HTML ép volt, az `alt` megvolt, mindkét változatnak
volt ára — az összes meglévő ellenőrzés elégedett volt. Ugyanaz a minta, mint pár
órával korábban az ár nélküli ételfotónál: a szerkezeti átalakítás elvitt valamit,
ami egyik rétegnek sem hiányzott.

**A gyökér-ok.** Egyetlen tételből csoportot csinálva a név logikai helye
megváltozik: tételnél a sor neve, csoportnál a változatok fölött kellene állnia. A
képleírást használtam névként, pedig az csak a képernyőolvasóhoz szól.

**Ami megakadályozza.** Új ellenőrzés: a csoport nevének legalább egy szótöve
jelenjen meg a látható szövegben (változatnevek vagy csoportleírás). A mai hibás
állapot visszatéve az audit megnevezi — igazolva. A szabály mind az öt meglévő
csoportra áll, a „Sült burgonya" → „Hasábburgonya" fajta eltérésekre is.

---

## 2026-12-25 — Tétel törlése után ár nélküli ételfotó maradt az étlapon

**Mi történt.** A frissen nyomtatott étlap szerint két Tempura Cordon Bleu
változat kikerült a kínálatból. A törlésük pontos volt: mindkét `mi-var` sor
eltűnt. A csoport **kerete, fotója és leírása viszont ott maradt** — nulla
tétellel és nulla árral. A vendég egy ételfotót látott volna leírással, ár
nélkül, egy olyan fogásról, amit már nem is lehet rendelni.

A hibát a renderelt oldal átnézése fogta meg, nem a teszt. **Semmi nem bukott
el tőle:** a HTML érvényes maradt, a 90 szöveges ellenőrzés zöld volt, és a
böngészős réteg sem nézte. Ha nem nézek rá, kimegy élesbe.

**Gyökérok.** A törlés a *sorokra* irányult, a *csoportra* nem. Egy csoport
akkor is létező, jól formált HTML, ha üres — a szerkezeti épség nem jelenti,
hogy van benne mondanivaló. A tesztrétegek addig a jelölés helyességét mérték
(van-e alt, nem törő szóköz-e az ezres tagolás), azt nem, hogy **minden
megjelenő menüelem hordoz-e árat**. Egy étlapon ez a tartalom minimuma.

**Megelőzés.**
- `audit.py`: „minden menüelemnek van ára” — minden `mi-group` és `mi`
  elemnek tartalmaznia kell árat. Az ellenőrzés bizonyítottan fog: egy
  visszatett ár nélküli csoporttal elbukik, eltávolítva zöld.
- A tanulság általánosabb: **a tétel törlése nem a sor törlése.** Ha egy
  csoport utolsó változata megy ki, a csoport megy vele; ha egy marad, a
  csoport önálló tétellé válik (így lett a marhapörkölt önálló, amikor a
  vadpörkölt kikerült).

## 2026-11-15 — A nagyító 71 napig törött képet adott az angol oldalon

**Mi történt.** Az `/en/` oldalon mind a 48 étlapfotó nagyítása törött képet
mutatott: sötét háttér, törött kép ikon, felirat. A generátor a relatív
útvonalakat gyökérrelatívvá írja át, mert az `/en/` alkönyvtárból a relatív
útvonal máshová mutat — de csak a `src` és a `href` attribútumokra. A `data-full`
(a bélyegkép teljes méretű párja) relatív maradt, így a lightbox az
`/en/assets/img/menu/...` címet kérte, ami 404. A magyar oldalon hibátlan volt.

A hiba a 2026-09-05-i változtatással került be, amikor a bélyegkép és a teljes
méretű kép szétvált, és megszületett a `data-full`. **71 napig** élt kint.

**Gyökérok — kettő, és a második a súlyosabb.**

*Egy:* az átírás **felsorolás** volt (`src|href`), miközben a szabály általános:
*minden* helyi útvonalat tartalmazó attribútumra érvényes. Egy új ilyen
attribútum csendben kimaradt. A felsorolás nem tudja, hogy nem teljes.

*Kettő:* a `render-check.py` **már nyitogatta a nagyítót** — csak épp azt mérte,
hogy a dialógus megnyílik, a szerepe `dialog`, és a fókusz bekerül. Mindez igaz
volt. Azt nem nézte meg senki, hogy **a kép be is tölt-e**. A mechanizmust
teszteltük, nem az eredményt. Egy böngészős ellenőrzés önmagában nem véd meg
semmitől; az számít, hogy mit állít.

**Megelőzés.**
- A generátor **bármelyik** attribútumot átírja, és utána **hangosan elbukik**,
  ha helyi útvonal relatív maradt. A következő ilyen attribútum nem 404-et tesz
  ki, hanem megállítja a generálást.
- `audit.py`: az angol oldalon nem maradhat relatív képútvonal — ez a szöveges
  rétegből is látszik, ha tudjuk, mit kell kérdezni.
- `render-check.py`: a nagyított kép `naturalWidth`-je nullánál nagyobb, mindkét
  nyelven. Ez az, ami a hibát tényleg elkapta volna.

**Ugyanebben a körben, ugyanezzel a mintával.** A `.mobile-nav a` szabály a
menüpontoknak adott krém színt — és elnyelte a benne álló arany hívógombot is,
mert specifikusabb nála. A gomb krém szöveget kapott aranyon: **1,73:1**, a
4,5:1-es küszöb töredéke, telefonon az egyetlen hívógombon. Megint az történt,
hogy egy széles szelektor olyasmit kapott el, amire nem írták. A `render-check`
mostantól minden látható gomb kontrasztját méri a saját hátterén.

**És egy harmadik, a tesztre magára.** A „nincs konzolhiba" ellenőrzés a
konzolszövegre épült, az viszont URL nélkül annyit mond: `Failed to load
resource`. Így a saját fájljaink hibája és a külső analitika elérhetetlensége
megkülönböztethetetlen volt — hálózat nélkül az ellenőrzés ok nélkül bukott.
Az ingadozó ellenőrzés rosszabb a hiányzónál: a pirosat tanulja meg az ember
figyelmen kívül hagyni. Szétvált két kérdésre: a hálózati hibákat **URL szerint**
ítéljük meg (saját erőforrás nem bukhat el), a JS-hibákat a konzolszöveg alapján.

**És egy negyedik, ugyanaznap, a saját javításomra.** A délelőtti körben írt négy
ellenőrzés közül **kettő túl szűk volt, és zöldet mutatott jelen lévő hibára**:

- A magyar tizedesvessző mintája vessző + *egy* számjegyet keresett. A `(0,33 l /
  0,75 l)` vessző + *kettőt* tartalmaz, így átcsúszott: az angol oldalon maradt
  magyar írásmód, az ellenőrzés mégis zöld volt.
- A nem törő szóköz ellenőrzése csak a `mi-price` elemeket nézte. Az árak másik
  fele a `v-price`, `dish-price` és `daily-price` elemekben, sőt a `data-en`
  attribútumok *értékében* áll — **27 ár maradt telefonon tördelhető**, zöld pipa
  mellett.

Mindkettőt egy másik átnézés találta meg, órákkal azután, hogy „javítva, zöld"
jelentettem. **A szűk ellenőrzés rosszabb a hiányzónál:** a hiányzóról tudjuk, hogy
nincs, a szűk viszont azt állítja, hogy megnézte. Ha ellenőrzést írunk egy hibára,
a mintát a hiba *osztályára* kell szabni, nem arra az egy példányra, amit láttunk.

**Hogyan került elő.** Friss szemű modellel futtatott átnézés. A jelentés 48
törött nagyítást állított — ez igaz volt. Ugyanaz a jelentés állította azt is,
hogy a láblécből hiányzik a Contact rovat: az nem volt igaz. **Az ellenőrzés nem
opcionális lépés a találat után; az ellenőrzés maga a munka.**

---

## 2026-09-05 — A fülsor ARIA-szerepet hirdetett, amit egyikünk sem teljesített

**Mi történt.** Az étlap öt füle `role="tab"` attribútummal, a sor
`role="tablist"`-tel volt megjelölve. Ebből semmi nem valósult meg: nem volt
`aria-selected`, nem volt `aria-controls`, a panelekből hiányzott a
`role="tabpanel"`, és a nyílbillentyűk nem csináltak semmit. Egérrel tökéletesen
működött, ezért hónapokig nem tűnt fel.

**Gyökérok.** Az ARIA-szerep **ígéret**, nem díszítés. Aki `role="tab"`-ot ír,
azt vállalja, hogy a fül a WAI-ARIA tabs mintát követi. A képernyőolvasó ezt
felmondja a látogatónak („fül, 1 az 5-ből"), a látogató pedig a nyílbillentyűhöz
nyúl — és nem történik semmi. **Rosszabb, mint ha ott sem lenne a szerep**: egy
sima gombsor legalább azt mondja, amit tud.

Ugyanez a minta, mint a némán elnyelt adatvédelmi link: a forrás helyesnek
látszott, csak épp nem azt csinálta, amit állított magáról.

**Megelőzés.** Az `audit.py` mostantól minden `role="tab"`-nál megköveteli az
`aria-selected`-et és egy létező elemre mutató `aria-controls`-t, ellenőrzi, hogy
pontosan egy fül van kiválasztva, és hogy annyi `tabpanel` van, ahány fül. A
`render-check.py` a böngészőben megnyomja a nyílbillentyűt, és megnézi, hogy a
kijelölés meg a panel tényleg követi-e. Mind a négy ellenőrzés szándékos
regresszióval tesztelve.

**Ugyanebben a körben, ugyanezzel a tanulsággal.** A `CLAUDE.md` hetekig
„55 ellenőrzést" írt, miközben 60 futott — pedig a dokumentum-elcsúszást már
őrizte egy audit-ellenőrzés. Csak épp a **szabályfájlra nem terjedt ki**. A
kapun kívül hagyott dokumentum ugyanúgy elavul, mint a többi; most már ő is
belül van.

---

## 2026-10-14 — A titok-szkennelés kivételi listája elavult, és lyukat hagyott

**Mi történt.** A pre-commit hook és az audit is kihagyott három fájlt a
titok-szkennelésből: `CLAUDE.md`, `tests/audit.py` és maga a hook. Lemérve: egyik
sem illeszkedett már a keresett mintákra — a kivétel tehát semmit nem védett,
viszont **egy valódi kulcs, amit valaki a `CLAUDE.md`-be illeszt, mindkét rétegen
átment volna.** Planted kulccsal igazolva: előtte átengedte, utána blokkolja.

**Gyökérok.** A kivétel annak idején indokolt volt: a fájlok tartalmazták a
keresett szövegeket. A *szöveg* azóta megváltozott, a *kivétel* nem. Egy olyan
szűkítés, ami egyszer indokolt volt, csendben fölöslegessé válik — és onnantól már
csak lyuk.

**Miért pont a CLAUDE.md a rossz hely egy kivételnek.** Ez az a fájl, amit az
ügynökök a leggyakrabban szerkesztenek, és amibe a legkönnyebben kerül be
beillesztett tartalom.

**Megelőzés.** A kivételi lista megszűnt (`skip = set()`), és egy ellenőrzés figyeli,
hogy ne kerüljön vissza. Ha egy fájl újra illeszkedni kezd a mintára, a fájlt kell
javítani, nem a szűrőt gyengíteni.

---

## 2026-10-14 — A szabályfájl 94-ről 134 sorra hízott

**Mi történt.** A `CLAUDE.md` hat hét alatt 94 sorról 134-re nőtt, mert minden új
tanulság mellé odakerült a története is.

**Gyökérok.** Minden egyes bővítés indokolt volt külön-külön. Együtt viszont pont azt
rontották el, amire a fájl való: egy hosszú szabálylistát átfutnak, nem elolvasnak.
A fájl maga írta le a helyes mintát — „a szabály rövid, az indoklás a
`MISTAKES.md`-ben él" —, és nem tartottuk be.

**Megelőzés.** Visszavágva 95 sorra, úgy, hogy mind a 26 kulcsfogalom és mind a
kilenc szabály megmaradt; csak a történetek költöztek a naplóba. Egy ellenőrzés
bukik, ha a fájl 120 sor fölé megy.

---

## 2026-08-31 — „Hand-coded" — másodszor csúszott vissza egy valótlan állítás

**Mi történt.** A showcase-dokumentumok hét helyen állították, hogy az oldal
„hand-coded" / „kézzel írt kód". Nem az: Claude Code-dal készült, emberi
irányítással. A tulajdonos ezt **már korábban is szóvá tette**, akkor kijavítottuk,
és azóta visszakúszott.

Ráadásul a dokumentumok **önmaguknak mondtak ellent**: a `PROJEKT-OSSZEFOGLALO.md`
záró bekezdése kimondja, hogy AI-asszisztenciával készült, a review-kérések pedig
két mondattal a „hand-written" után írják le, hogy „built by directing an AI coding
assistant".

**Gyökérok.** A javítás egyszeri szövegcsere volt, nem szabály. Egy állítás, amit
semmi nem ellenőriz, visszakerül, amikor a szöveget legközelebb átírják — különösen,
ha jól hangzik.

**Miért számít.** Ezek nem belső jegyzetek, hanem bemutatkozó anyagok. Egy valótlan
állítás bennük nem stílushiba, hanem hitelességi kockázat — és pont az ellenkezőjét
éri el annak, amit a projekt bizonyítani akar: hogy egy ember a megfelelő
AI-eszközökkel végponttól végpontig le tud szállítani egy valódi terméket.

**Megelőzés.** Audit-ellenőrzés, ami minden gyökérszintű `.md` fájlban bukik a
`hand-coded`, `hand-written HTML/CSS/JS` és `kézzel írt kód` mintákra, megnevezve a
fájlt és a talált szövegrészt. A legitim használatot (`srcset` kézzel írása, „ne
szerkeszd kézzel a generált oldalt", „kézzel átmásolt vélemény") nem érinti.
Szándékos regresszióval tesztelve.

---

## 2026-08-30 — Az ellenőrzések elvileg nem láthatták a hibákat

**Mi történt.** 2026-08-29-én hét hiba került elő egyszerre. Mind a hét az oldal
születése óta bent volt (`setLang`, `.hp`, `.mi-thumb`: 2026-08-06; a szűrő:
2026-08-24). Nem keletkeztek — csak addig senki nem nézett rájuk.

**Gyökérok.** 56 ellenőrzésből **nulla** nyitotta meg az oldalt; mind szövegként
olvasta a fájlokat. Mind a hét hiba olyan volt, ami csak a renderelt DOM-ban
látszik: a HTML forrás mindegyiknél helyes volt, a kimenet nem. Ezt nem
gondossággal lehet megoldani, mert szöveges ellenőrzés *elvileg* nem képes rá,
akárhány van belőle.

**Egy második ok.** Ugyanazt a fordítást két mechanizmus végezte — a generátor
build-időben, a `setLang()` futásidőben —, két külön hibakészlettel. A szűrő
kizárólag a futásidejű ág miatt létezett, és épp ő tette tönkre az adatvédelmi
linket.

**Megelőzés.**
- `tests/render-check.py`: 45 ellenőrzés igazi böngészőben, CI-ban minden push-ra.
  A tegnapi hétből hetet elkapott volna. Első futásán talált egy addig ismeretlen
  hibát is: 320 px-en a `white-space:nowrap` gombfelirat szétfeszítette az oldalt.
- A futásidejű nyelvváltó megszűnt: a gomb sima link `/en/`-re. Ezzel eltűnt
  `setLang`, a szűrő, a `data-hu` árnyékattribútumok és a `localStorage` —
  83 sor JS és egy egész hibacsalád.

**Amit ebből tanultunk.** Nem több szem kellett, hanem egy olyan ellenőrzés, ami
másképp néz. Három AI-értékelő vitatkozott a szűrőről; egyik sem vette észre,
hogy közben elront egy megfelelőségi linket. Egy böngésző, ami megnyitja az
oldalt, azonnal látta.

---

## 2026-08-29 — A `data-en` elnyeli az elem törzsét (3. előfordulás → szabály lett)

**Mi történt.** Ugyanaz a gyökérok három különböző álruhában, mind ugyanazon a napon:

1. Beágyazott azonos nevű elem esetén a generátor regexe a *legelső* záró tagnél
   fejezi be az elem törzsét, és lógó záró taget hagy a kimenetben.
   (`<div data-en="A">x <div>y</div></div>` → `<div>A</div></div>`)
2. Az `alt` és `aria-label` attribútum fordítatlanul maradt az angol oldalon —
   60 `alt`-ból 36, 8 `aria-label`-ből 7. A `data-en` az elem *szövegét* cseréli,
   az attribútumokat nem érinti. Egy vak, angolul beszélő látogatónak az egész
   képréteg magyarul szólt.
3. **A honeypot `<input>` mező eltűnt az angol oldalról.** A `data-en` a `<label>`
   teljes törzsét lecserélte, és elvitte a benne lévő mezőt is. Az angol űrlap
   spamvédelem nélkül ment ki — nem tudni, mióta.

**Gyökérok.** A `data-en` nem szöveget cserél, hanem **az elem teljes tartalmát**.
Minden, ami az elemben van — beágyazott elem, űrlapmező, kép —, elvész, hacsak a
fordítás vissza nem hozza. Ez a mechanizmus végig ugyanaz volt; csak háromféle
tünetet produkált, és a tünetekre külön-külön reagáltunk.

**Miért nem bukott ki hamarabb.** Az űrlap-ellenőrzés csak a magyar forrást nézte,
a generált angol oldalt nem. Az „angol oldal friss-e" ellenőrzés (`--check`) pedig
csak azt hasonlítja, hogy a commitolt fájl egyezik-e a generátor kimenetével —
ha a generátor rontja el, ez **bebetonozza** a hibát, nem elkapja.

**Megelőzés.** Négy ellenőrzés a `tests/audit.py`-ban, mindegyik szándékos
regresszióval tesztelve:
- nincs azonos nevű beágyazott elem `data-en`-en belül
- a `data-en` nem nyel el funkcionális elemet (`input`, `select`, `img`, …)
- minden magyar `alt`/`aria-label` mellett ott a `data-en-*` fordítás
- az angol űrlapon ugyanannyi mező van, mint a magyaron

Szabállyá desztillálva a `CLAUDE.md`-ben (4. pont).

---

## 2026-08-29 — A `sips` újratömörítés nagyobb fájlt csinált

**Mi történt.** Az étlap-bélyegképeket „optimalizáltam" `sips -s formatOptions 68`
paranccsal. 2948 KB → 2984 KB. Ugyanez `og-image.jpg`-vel (164→188 KB) és
`video-sk.jpg`-vel (76→132 KB).

**Gyökérok.** Egy már hatékonyan tömörített JPEG újrakódolása nem feltétlenül
kisebb — a `sips` nem őrzi meg az eredeti kvantálási táblát és kromasegmentálást.
A „minőség 68" nem abszolút méret-ígéret.

**Megelőzés.** Kép-optimalizálás után **mindig mérni**, és visszaállítani, ami
nagyobb lett. A valódi nyereség nem az újratömörítésből jött, hanem abból, hogy
a rossz *formátumot* (fotó PNG-ben) és a rossz *méretet* (720 px egy 62 px-es
helyre) javítottuk.

---

## 2026-08-29 — Elhittem egy értékelő állítását ellenőrzés nélkül

**Mi történt.** Egy külső értékelő azt írta, a magyar impresszumnak nem kell
tartalmaznia a tárhelyszolgáltatót. Kételkedtem benne, és **tévedtem** — az
Ekertv. 4. § h) 2014 óta kötelezővé teszi.

Fordítva is megtörtént: egy másik értékelő szerint „7 MB tönkreteszi az LCP-t",
és majdnem nekiálltam a rossz problémát javítani. Mérve a valódi kezdeti
képsúly 564 KB volt — a 62 képből 56 lazy.

**Gyökérok.** Külső értékelő állítása **adat, nem tény**. Mindkét irányban:
sem elfogadni, sem elutasítani nem szabad mérés vagy forrás nélkül.

**Megelőzés.** Minden ellenőrizhető állítás mérés vagy jogszabályi forrás ellen
fut, mielőtt kódot érintenék. A mai körben ez négy hamis állítást szűrt ki — és
közben, épp az ellenőrzés során bukott ki a két legsúlyosabb valódi hiba.
