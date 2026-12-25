# Angol szöveg — javaslatok jóváhagyásra

**Dátum:** 2026-11-15 · **Átnézve és részben alkalmazva:** 2026-12-25

> ## Állapot 2026-12-25-én
>
> Végignézve. **43 angol szöveg megváltozott** öt commitban (`645616f`…`ac2175d`),
> és **három új ellenőrzés** került be, amitől a 91 → 94 lett. Mérve: az audit 94/94
> zöld, mindegyik új kapu szándékos regresszióval igazolva.
>
> **Ami bekerült:** az 1. szakasz ételnevei és leírásai (a tisztán fordítási hibák),
> a 3. szakasz GYIK- és űrlapszövegei, és a 4. szakasz mért következetlenségeiből
> négy: a helyesírási regiszter, a hiányjel, a navigáció sorrendje és az
> árformátum.
>
> **Ami szándékosan kimaradt:** a 2. szakasz egésze (hero, történet, Thai SELECT —
> ez a márkaüzenet, Ferenc döntése), a 3. szakaszból a véleményszakasz szövegezése
> és a rendezvény-eyebrow, a 4. szakaszból a „Reviews” címke és a magyar fogások
> háromszori felsorolása, és az 5. szakasz **mind a 19 ténykérdése**.
>
> **Az átnézés közben előkerült, amit ez a fájl nem tartalmazott:** három főoldali
> kártyán az angol ár a december 25-i frissítés után is a régi maradt, és úgy ment
> ki élesbe (a magyar oldal 3 590 / 5 510 / 3 750 Ft-ot mutatott, az angol
> 3 290 / 5 310 / 3 550-et). Lásd `MISTAKES.md`.
>
> **Ferenc válaszai 2026-12-25-én (az 5. szakaszban jelölve):** van kilátás a Hősök
> terére, tehát az „overlooking” marad · a napi menü kínálata állandó, ezért az angol
> neve `Lunch menu` / `Set lunch menu` lett · a Panang földimogyoró-tartalma nem
> ismert, de az allergén-tájékoztatás az étlapon és az oldalon is ott van, tehát a
> leírás nem változik. **Marad 16 ténykérdés, plusz egy új:** hány fogás a napi menü?
> Az oldal kettőt állít, a konyha nem erősítette meg.
>
> **Új, az átnézés óta nyílt kérdés:** a GYIK hangneme most nyelvenként eltér — az
> angol vendéghangú lett („Where exactly are you?”), a magyar keresőszavas maradt
> („Hol található a Khraw Pak Thai?”). Ez az 5. szakasz utolsó kérdése, és most már
> döntést kíván, nem csak választ.

Négy egymástól független átnézés, külön szemüvegekkel. Minden sor a magyar forrás
(`site/index.html`) egy `data-en` attribútumára vonatkozik — az angol oldal generált,
kézzel nem szerkesztjük.

**Hogyan használd:** a „Jóvá" oszlopba írj `i`-t, amit kérsz. Ami üresen marad, az nem
kerül bele. Utána lefuttatom, újragenerálom az angol oldalt, és mindkét tesztréteg zöld
kell legyen, mielőtt commitolom.

**Ellenőrzés oszlop:** amit én magam megnéztem a fájlban a jelentés után.
`✓` = ellenőriztem, igaz · `⚠` = elavult vagy pontatlan · `?` = ténykérdés, csak te tudod

---

## 1. Étlap — ételnevek és leírások

*Az átnézés 9 ellenőrizhető állításából 9 bizonyult igaznak; egy találata elavult volt.*

| Jóvá | Ell. | Hol | Mostani angol | Javaslat | Miért |
|---|---|---|---|---|---|
|  | ✓ | Galuska | `Egg noodles` | `Galuska <em>(Hungarian egg dumplings)</em>` | Az „egg noodles" thai étlapon kínai tojásos tésztát jelent; a vendég mást kap, mint amire számít. |
|  | ✓ | Rántott sertéskaraj | `Breaded pork chop` | `Breaded pork cutlet` | A „pork chop" angolul csontos szelet; a klopfolt karaj „cutlet". |
|  | ✓ | Tojásos jázmin rizs | `Jasmine rice with egg` | `Egg fried rice` | A leírás wokban sült rizsről szól; a mostani név főtt rizsre tett tojásnak hangzik. |
|  | ✓ | Americano | `Americano / long coffee` | `Americano / lungo` | A „long coffee" tükörfordítás. |
|  | ✓ | Rántott sajt | `Breaded fried cheese` | `Rántott sajt <em>(breaded fried cheese)</em>` | Magyar klasszikus — a magyar név az érték, ahogy a Sztrapacskánál is. |
|  | ✓ | Sztrapacska leírás | `Creamy sheep's curd potato dumplings topped with crispy bacon.` | `Tossed in creamy sheep's curd and topped with crispy bacon.` | A név melletti magyarázat már elmondja ugyanezt — a leírás most szó szerint ismétel. |
|  | ✓ | Pad Kra Prao | `Chili-garlic wok with Thai basil…` | `Chili-garlic stir-fry with Thai basil…` | Angolul a „wok" a serpenyő, nem az étel. |
|  | ✓ | Wok ételek (csoportcím) | `Wok dishes` | `From the wok` | Ugyanaz a „wok mint étel" hiba; a „From the wok" bevett étlapcím. |
|  | ✓ | Thai curry (csoportcím) | `Thai curry` | `Thai curries` | A többi cím többes számú, és négy curry van alatta. |
|  | ✓ | Osztrigaszószos marhahús | `Tender beef in a silky oyster sauce with broccoli.` | `Tender beef and broccoli in a glossy oyster sauce.` | A „silky" **négyszer** szerepel az angol oldalon — lemérve. |
|  | ✓ | Panang curry | `…with the aroma of kaffir lime leaves.` | `…scented with makrut lime leaves.` | A „kaffir" szót az angol gasztroírás ma kerüli; a „makrut lime" a bevett alak. |
|  | ✓ | Grillezett garnéla saláta | `Flame-grilled shrimp, wild rocket, …` | `Flame-grilled shrimp, rocket, …` | A „wild" nincs a magyarban, a fordító tette hozzá. |
|  | ✓ | Pörköltek (csoportleírás) | `Slow-simmered, rich and flavourful stews with tender meat.` | `Pörkölt — Hungary's slow-simmered stew: thick, rich sauce and meat cooked until tender.` | A mostani mondat bármely ország bármely ragujára igaz, és kihagyja az egyetlen szót, amit a vendég keres. |
|  | ✓ | Marhapörkölt / Vadpörkölt | `Beef stew` / `Game stew` | `Beef stew <em>(marhapörkölt)</em>` / `Game stew <em>(vadpörkölt)</em>` | A magyar név zárójelben segít a pincérnél rendelni. |
|  | ✓ | Vadpörkölt kiegészítő | `+ potato dumplings: 990 Ft` | `+ sztrapacska (potato dumplings): 990 Ft` | Két sorral lejjebb ugyanez az étel Sztrapacska néven szerepel. |
|  | ✓ | Rántott fogások (csoportcím) | `Breaded dishes · sides chosen separately` | `Schnitzels & breaded classics · sides ordered separately` | A „breaded dishes" konyhai kategória, nem étlapcím. |
|  | ✓ | Rántott húsok (csoportleírás) | `…or pounded pork chop, in a crispy golden crust.` | `Schnitzel-style: …or pork loin pounded thin, in a crisp golden crumb.` | A „schnitzel" az a szó, amiről a közép-európai turista azonnal tudja, mit kap. |
|  | ✓ | Gulyásleves | `Tender beef, potato, pinched noodles, sweet-spicy paprika broth.` | `Tender beef, potato and csipetke (hand-pinched noodles) in a paprika broth.` | A „sweet-spicy" nincs a magyarban és thai szószra utal; a „csipetke" viszont pont az, amiért gulyást rendelnek. |
|  | ✓ | Tom Yum | `Sour and fiery classic with lemongrass and galangal.` | `Thailand's classic hot-and-sour soup with lemongrass and galangal.` | Az angol bevett kifejezés a „hot-and-sour"; a „classic" főnév nélkül lóg. |
|  | ✓ | Tom Kha | `Silky, creamy coconut milk soup with gentle Thai aromas.` | `Silky coconut milk soup, mild and fragrant.` | A „gentle Thai aromas" semmit nem mond, a „silky, creamy" kétszer ugyanaz. |
|  | ✓ | Sukiyaki | `Comforting one-pot dish with glass noodles…` | `Thai-style suki: a comforting bowl of glass noodles…` | Az „one-pot dish" az „egytálétel" tükörfordítása, és a név japán ételt idéz. |
|  | ✓ | Pad See Ew | `…egg and Thai broccoli.` | `…egg and Chinese broccoli.` | „Thai broccoli" néven angolul nem ismert zöldség (lásd kérdés). |
|  | ✓ | Pad Kra Tiam Pik Tai | `Toasted garlic and pepper bites, non-spicy…` | `Garlic-and-pepper stir-fry, not spicy…` | A „bites" a „falatok" tükörfordítása és snacket ígér. |
|  | ✓ | Rákos tavaszi tekercs | `…served with sprouts and sweet chili sauce.` | `…served with bean sprouts and sweet chili sauce.` | Brit olvasónak a magában álló „sprouts" kelbimbó (lásd kérdés). |
|  | ✓ | Sült tavaszi tekercs | `Crispy pastry rolls with fresh lettuce…` | `Fried until crisp, served with fresh lettuce…` | A „pastry rolls" péksüteményt jelent, és a név már kimondja, hogy tekercs. |
|  | ✓ | Tenger gyümölcsei saláta | `Deep-fried seafood mix, …` | `Crisp-fried mixed seafood, …` | A „seafood mix" angolul a fagyasztott zacskó neve. |
|  | ✓ | Burgerek | `Angus double` / `Angus double bacon` | `Double Angus` / `Double Angus Bacon` | Angolul a „double" elöl áll. |
|  | ✓ | Borok | `White / rosé / red wines` / `Bottled wines` | `Wine by the glass – white / rosé / red` / `Wine by the bottle` | Az angol étlap „by the glass / by the bottle" párt használ. |
|  | ✓ | Napi menü (menüpont, 3 helyen) | `Daily menu` | `Lunch menu` | A „daily menu" naponta változó étlapot ígér (lásd kérdés). |
|  | ✓ | Napi menü felirat | `Daily offer · lunch` | `Weekday lunch · two courses` | A „daily offer" napi akciónak hangzik. |
|  | ✓ | Napi menü cím | `Daily lunch menu` | `Set lunch menu` | Fix áras, választható fogású ebédre ez az angol szó (lásd kérdés). |
|  | ✓ | Napi menü — Satay | `Satay chicken` | `Chicken satay` | Angolul fordított a szórend. |
|  | ⚠ | Italok kiszerelése | `(0,25 l)` stb. | — | **Már javítva ma.** Az angol oldalon most `(0.15 / 0.25 / 0.33 / 0.5 / 0.75 l)` — lemérve. Az átnézés a magyar forrásból következtetett. |

**Megvalósítási megjegyzés:** ahol a *név* változik (Galuska, Rántott sertéskaraj,
Tojásos jázmin rizs, Rántott sajt), a kép `data-en-alt` szövegét is igazítani kell,
különben a felirat és a képleírás elválik.

---

## 2. Meggyőző szövegek — hero, történet, Thai SELECT, napi menü

**A két nagy kérdésre a válasz:** az átnézés szerint a „fusion" az angolban többet
veszít, mint amit hoz, és az „authentic" ismétlése elgyengíti azt az egy helyet, ahol
bizonyított. Lemérve: `fusion` 6×, `authentic` 14× a látható szövegben.

| Jóvá | Ell. | Hol | Mostani angol | Javaslat | Miért |
|---|---|---|---|---|---|
|  | ✓ | Hero eyebrow | `Thai–Hungarian fusion cuisine · Budapest` | `Thai kitchen · Hungarian classics · Budapest` | Angolul a „fusion" egy tányéron kevert konyhát jelent; itt egymás mellett állnak, és a szó csendben szembemegy a Thai SELECT-tel. |
|  | ✓ | Hero lead | `A Thai–Hungarian fusion restaurant: Thai SELECT-certified authentic Thai cuisine and true Hungarian classics at one table. Whether you come to explore or to stick with what you know, you will eat well.` | `Thai SELECT-certified Thai cooking and proper Hungarian classics at the same table. Whether you're feeling adventurous or want something familiar, you'll eat well.` | Az eyebrow egy sorral fentebb már kimondta a fusiont; a „certified" magában hordozza az „authentic"-ot; a „you will eat well" a „jóllaknak" tükörfordítása. |
|  | ✓ | Hero h1 | `Authentic Thai restaurant<br>overlooking Heroes' Square` | `Authentic Thai restaurant<br>beside Heroes' Square` | Az „overlooking" **4×** szerepel, ebből 3 egy képernyőn; a magyar h1 csak annyit mond, „a Hősök terénél". |
|  | ✓ | USP 1. kártya | `Real Thai recipes with lemongrass, galangal and kaffir lime…` | `Thai recipes with lemongrass, galangal and kaffir lime…` | A fölötte lévő címsor már azt mondja, „Authentic Thai" — a „Real" ugyanaz másodszor, két sorban. |
|  | ✓ | USP 3. kártya | `Craving a fiery Tom Yum or a plate of stew? Your whole group can be happy at one table.` | `Thai and Hungarian dishes on the same menu — order from both.` | Majdnem szó szerint ugyanez a kérdés lejjebb is szerepel; az egyiknek mennie kell. |
|  | ✓ | USP 4. kártya | `A few minutes' walk from Andrássy Avenue, City Park and the Széchenyi Baths.` | **törlés** | Szinte szó szerint ugyanez a Kapcsolat szakaszban is ott van, ahol útvonaltervezéshez tényleg kell. |
|  | ✓ | Magyar fogások, h2 | `We make our Hungarian dishes with the same care` | `The goulash is not an afterthought` *(óvatosabb: `We take the Hungarian half just as seriously`)* | A közvetlenül alatta lévő bekezdés már azt mondja, „with the very same care and quality". |
|  | ✓ | Magyar fogások, bevezető | `…but here at Heroes' Square, in the heart of Budapest… the very same care and quality… Whether you crave a fiery Tom Yum or a plate of beef stew, you get the real thing.` | `…but here by Heroes' Square… The goulash, the stew, the breaded cutlet and the Angus burgers come out of the same kitchen, held to the same standard as our Thai dishes. Order a fiery Tom Yum or a plate of stew: either way, you get the real thing.` | A `beef stew` **4×** szerepel az oldalon; az „in the heart of Budapest" **nincs benne a magyarban**; a „same kitchen, same standard" konkrét, a „same care and quality" csak állítás. |
|  | ✓ | Thai SELECT h2 | `Thai SELECT — the seal of genuine Thai cuisine` | `Thai SELECT — Thailand's own seal of approval` | A „seal of approval" az angol állandósult fordulat; a „Thailand's own" a bizonyítékot teszi a címsorba. |
|  | ✓ | Thai SELECT 1. bek. | `…restaurants that serve genuinely authentic Thai food, prepared with proper ingredients, real Thai spices and traditional cooking methods.` | `…restaurants that cook authentic Thai food: the right ingredients, genuine Thai spices and traditional methods.` | A „genuinely authentic" ugyanaz kétszer, a „proper / real" megint — és ez szívja el az utána jövő ütős mondat erejét. |
|  | ✓ | Thai SELECT ikonkártya | `Awarded by the Royal Thai Government` | **törlés** | Két bekezdéssel fentebb ugyanez már szerepel, bővebben. |
|  | ✓ | Történet 1. bek. | `We opened our first kitchen in 2023… Our big debut came at the Thai Festival…` | `We opened our first restaurant in 2023 — purely Thai, in Buda. We made our name at the Thai Festival in the Museum Garden, where we quickly became a favourite with the Hungarian food blog Street Kitchen.` | Angolul éttermet nyit az ember, nem „kitchen"-t, és nem lehet „debut"-ja annak, ami már nyitva van; a Street Kitchen csak akkor jelent valamit, ha megírjuk, hogy **magyar** gasztroblog. |
|  | ✓ | Történet 2. bek. | `…one of the city's busiest spots, right next to Heroes' Square.` | `…into the middle of it all, right beside Heroes' Square.` | A „busiest spot" a bérbeadónak jó érv, a turistának zsúfoltságot és zajt ígér. |
|  | ✓ | Történet 3. bek. | `At our new home we saw… the familiar flavours of home… without ever letting go of our authentic Thai roots… That is how our Thai–Hungarian fusion cuisine was born.` | `Here we found that many guests were also after familiar Hungarian flavours. So we added Hungarian classics to the menu — without giving up any of our Thai cooking. Now nobody has to choose: green curry at one end of the table, stew at the other. That is how a Thai kitchen ended up serving goulash.` | A „home" egy mondaton belül kétszer, két értelemben; angolul a gyökereket nem lehet „letting go"; a zárómondat állítás ott, ahol egy kép elvégzi. |
|  | ✓ | Street Kitchen kártya | `Street Kitchen · Featured` | `Street Kitchen · In the press` *(vagy `Read the review`)* | A „Featured" nem mondja, amit a magyar: hogy **írtak róluk** — és épp ezzel érdemes kereskedni. |
|  | ✓ | Napi menü eyebrow + cím | `Daily offer · lunch` + `Daily lunch menu` | `Lunch offer` + `Two-course set lunch` | A „Daily… daily" két sorban ismétlődik, és a „daily menu" angolul naponta változó kínálatot ígér. |

---

## 3. Gyakorlati szövegek — GYIK, rendezvény, kapcsolat, vélemények

⚠️ **Két sor veszélyes elemet érint** — ezeknél a `data-en` olyan elemen ül, ami mást is
tartalmaz. A csere csak úgy mehet, ha a fordítás visszahozza. *(Ma felvettem az `<a>`-t
az audit tiltólistájára, és szándékos regresszióval bizonyítottam, hogy fog — szóval
ezt most már a kapu is őrzi.)*

| Jóvá | Ell. | Hol | Mostani angol | Javaslat | Miért |
|---|---|---|---|---|---|
|  | ✓ | Küldő gomb | `Send request` | `Ask for a quote` | Nem mondja meg, mit küld és mit kap vissza; a szekciócím már „Request a quote". |
|  | ⚠️ | Űrlap alatti jegyzet — **linket tartalmaz** | `We usually reply within 1–2 business days. For allergies and dietary needs, please call us — that way we record them precisely.` | `We usually reply within 1–2 working days. For allergies or dietary needs, call us on +36 70 616 8263.` + az escape-elt adatvédelmi link változatlanul | A „that way we record them precisely" magyarázkodás; a telefonszám itt kell, nem három szekcióval lejjebb. |
|  | ⚠️ | Üzenet mező címkéje — **`<textarea>` a `<label>`-ben** | `Message` | `Anything else we should know?` | A dátum, létszám és típus után a „Message" nem mond semmit. A `data-en` maradjon a `<span>`-en. |
|  | ✓ | GYIK 1. kérdés | `Where is Khraw Pak Thai located?` | `Where exactly are you?` | Így beszél magáról egy oldal, nem így kérdez egy vendég. |
|  | ✓ | GYIK 3. kérdés | `Do you offer takeaway and delivery?` | `Can I take it away, or have it delivered?` | A vendég nem azt kérdezi, mit „ajánl" az étterem, hanem mit tehet ő. |
|  | ? | GYIK 3. válasz | `Yes. Besides dine-in, you can order for takeaway or home delivery — the easiest way is via Wolt.` | `Yes, both. Delivery goes through Wolt. For takeaway, call us on +36 70 616 8263…` | **Az elvitel módját neked kell megmondanod** — az átnézés szándékosan nem tippelt. Ma a vendég csak a házhozszállításról kap fogódzót. |
|  | ✓ | GYIK 4. kérdés | `Are there mild and Hungarian dishes too?` | `Is everything spicy — and do you have Hungarian food?` | A vendég félelme az, hogy minden csípős. |
|  | ✓ | GYIK 5. válasz | `Yes. Our authentic Thai cuisine is officially recognised with the Thai SELECT Casual certification by the Ministry…` | `Yes — officially. The Ministry of Commerce of the Royal Thai Government awarded us its Thai SELECT Casual certification.` | A mostani mondat az autentikusságot az „autentikus" szóval bizonyítja, és három birtokos szerkezetet tol egymásra. |
|  | ✓ | Rendezvény eyebrow | `Events & catering` | `Events & private hire` | A „catering" kitelepülést ígér, a szekció viszont csak helyben tartott rendezvényről szól. |
|  | ✓ | Rendezvény bevezető | `…around our Thai–Hungarian fusion cuisine… we will put together a tailored offer.` | `…built around our Thai–Hungarian fusion menu… we will come back with an offer.` | Fordításszagú üzleti nyelv. |
|  | ✓ | Vélemények — forrás | `Our public rating on Google. We do not copy the reviews across to this page.` | `Read them on Google, unedited — including the critical ones.` | A vendéget nem érdekli, mit **nem** másolunk ide. *(A politika nem változik: továbbra sincs véleményszöveg az oldalon.)* |
|  | ✓ | Vélemények — panel | `We would rather you read them where they are — unedited, the critical ones included. Our guests write them on Google, and that is where they belong.` | `Come in and add yours.` | Két mondat magyarázkodás egy belső döntésről, ott, ahol egy hívó mondatnak van helye. |
|  | ✓ | „Zárva" állapot (`script.js`) | `● Currently closed – opens at 11:00` | `● Closed right now – open again from 11:00` | Gépi hangú, és este tízkor azt sugallja, hogy ma még nyitnak. |
|  | ✓ | Lábléc márkaleírás | `true Hungarian classics` | `real Hungarian classics` | Az „igazi" angolul „real"; ugyanez a hero leadjében is. |

---

## 4. Következetesség — mérve, nem benyomásra

| Jóvá | Ell. | Mi | Mért állapot | Javaslat |
|---|---|---|---|---|
|  | ✓ | **A két főoldali kártya neve nincs az étlapban** | `Cashew chicken` → az étlapon `Pad Med Mamuang (cashew)`; `Tempura chicken` → az étlapon `Tempura falatok` | A kártya neve igazodjon az étlaphoz, különben a vendég nem találja meg |
|  | ✓ | **A „from" ezeken hibás** | `from 5,310` a *csirkés* ár (a sor minimuma 4 950); `from 3,550` szintén csirkés (minimum 2 830) | Vagy a valódi minimum, vagy a „from" törlése |
|  | ✓ | **Kétféle árformátum egy oldalon** | kártyákon `3,290 Ft` (angol), étlapsorokban `3 290` (magyar), JSON-LD-ben `4000–6000 Ft` | Egy angol formátum végig |
|  | ✓ | **Helyesírási regiszter kevert** | brit próza (`favourite` 2, `flavour(s)` 4, `savoury`, `centre`, `recognised`, `takeaway` 3) + amerikai étlap (`chili` 12, `program` 1, `Whiskey` 1) | Brit, mert a próza már az: `chili`→`chilli`, `program`→`programme`, `Whiskey`→`whisky`, `og:locale`→`en_GB` |
|  | ✓ | **A helyszín hatféleképpen** | 17 helyen 6 forma: `by` / `overlooking` / `right next to` / `at` / `Right at` / `direct view over` | Egy alapformula (`by Heroes' Square`), a kilátás-állítás **egy** helyen |
|  | ✓ | **A navigáció sorrendje fordított** | nav: `Our story, Thai SELECT, Daily menu…` — az oldalon: `daily, thaiselect, story` | A nav kövesse az oldal sorrendjét |
|  | ✓ | **A „Reviews" címke rossz elvárást kelt** | a szakaszban nincs véleményszöveg, csak értékelés | `Google rating` *(magyarul `Értékelés`)* |
|  | ✓ | **Vegyes hiányjel** | 3 göndör (’) vs 19 egyenes (') | Egyféle |
|  | ✓ | **A magyar fogások felsorolása 3×** | USP, „Not just Thai", GYIK | A GYIK marad, a másik kettőből egy rövidül |

---

## 5. Kérdések — ezekre csak te tudsz válaszolni

Ezek **ténykérdések**, nem szövegezés. Amíg nincs rájuk válasz, nem nyúlok hozzájuk.

**Konyha és étlap**
- A **Tom Jeud** harmadik változata sertés vagy garnéla? *(A fejléc garnélát ígér, a sor sertést mond, az ár mindháromnál azonos.)*
- A **Pad Kra Prao** szent (holy) vagy thai bazsalikommal készül? Két külön növény.
- A **Pad See Ew** „thai brokkolija" kai-lan vagy sima brokkoli? *(„Thai broccoli" néven angolul nem létezik.)*
- A **Massaman** burgonyája tényleg sült, vagy a curryben fő?
- ~~A **Panang**ban van földimogyoró?~~ **MEGVÁLASZOLVA 2026-12-25:** Ferenc nem tudja.
  Az étlap és az oldal is tájékoztat („Az allergénekről kérdezd szakácsainkat!” — mérve:
  a napi menü **és** az étlap szekcióban is ott áll), a szóbeli tájékoztatás pedig a
  19/2017 (V. 8.) FM rendelet szerint megfelelő. A leírás nem változik.
- A **csokoládé szuflé** valódi szuflé, vagy folyós közepű lávasüti? *(Ha az utóbbi, a **név** a hibás.)*
- A **vadpörkölt** milyen vad? *(Angolul a `venison` vagy `wild boar` sokkal többet ad el, mint a `game`.)*
- A **halételek** milyen halból? *(A `sea fish` angolul szokatlan.)*
- A **Panang curry ára** — byte-azonos a Pad Thaijal és a Pad See Ew-val, ~1 200 Ft-tal drágább a másik három currynél. Szándékos vagy másolás?
- ~~A **napi menü** kínálata állandó vagy naponta változik?~~ **MEGVÁLASZOLVA 2026-12-25:**
  állandó. **Forrás: Ferenc szava** — a tételek adottak, és közülük lehet választani.
  Az oldal öt előételt/levest és négy főételt sorol konkrétan. **A nyomtatott tábla
  tételeit nem mértem**: a 2026-12-25-i árösszevetés csak az időt (11:00 → 12:00) és az
  árat (3 490 → 4 290) rögzítette róla. Előbb azt írtam ide, hogy a tábla ugyanezeket
  sorolja — ez mérés nélküli állítás volt, javítva.
  **Alkalmazva:** `Daily menu` → `Lunch menu` (3 helyen), `Daily offer · lunch` →
  `Weekday lunch`, `Daily lunch menu` → `Set lunch menu`.
  **Nyitva maradt: hány fogás a menü?** Ferenc nem tudja. A feliratba először
  „two courses”-t írtam — kivettem, mert állítás lett volna. De a szekció leírása
  mindkét nyelven állítja („Válassz egy előételt vagy levest, majd egy főételt” /
  „Choose a starter or soup, then a main course”), és ezt a mondatot senki nem
  erősítette meg. **Ellenőrizendő a konyhában vagy a nyomtatott táblán.**

**Tények, ahol az angol többet állít a magyarnál**
- Az **Angus burgeren cheddar** van? *(Magyarul „olvadt sajt", angolul „melted cheddar".)*
- Az **„in the heart of Budapest"** szándékos? *(A magyarban nincs, és a Hősök terét angolul nem szokás a város szívének nevezni.)*
- ~~Az **„overlooking Heroes' Square”** igaz?~~ **MEGVÁLASZOLVA 2026-12-25:** igen, van
  kilátás a Hősök terére. Az állítás marad. *(Ami nyitott: öt helyen mondjuk el, hat
  különböző megfogalmazásban — az ismétlés csökkentése a 2. szakasz kérdése, nem ezé.)*
- A **„The way our grandmothers made it"** — kinek a nagymamája? *(A történet szerint a konyha thai. Ha van mögötte magyar nagymama vagy magyar szakács, azt kimondva ez lehetne az oldal legjobb mondata.)*

**Működés**
- **Hogyan megy az elvitel?** Telefon és átvétel, Wolt-átvétel, vagy bejön és megvárja?
- **E-mailben válaszoltok** az ajánlatkérésre? *(Akkor a `We will email you back` többet mond.)*
- **Van kitelepülős catering?** *(Ha igen, maradhat a szóban; ha nincs, ki kell venni.)*
- **Kell-e foglalni?** *(Turistanegyedben ez a leggyakoribb kérdés, és nincs a GYIK-ben.)*
- A **GYIK kérdései** vendéghangon vagy keresőszóval? *(A `data-en` kérdésekből generálódik a FAQPage strukturált adat is — a vendéghang jobb szöveg, a mostani jobb keresőszó.)*

---

## 6. Amit NEM javaslok, vagy már megoldott

- **Italok tizedesvesszője** — ma javítva, az angol oldalon mind pont. *(Egy átnézés ezt még hibaként jelentette: a magyar forrásból következtetett.)*
- **A „Contact" hiányzik a láblécből** — hamis, van Contact rovat. *(Anchor-link tényleg nincs rá, az külön kérdés.)*
- **NaturAqua kiszerelése** — ma javítva. *(Ezt viszont először tévesen hamisnak mondtam: igaz volt.)*
- **A véleménypolitika** — nem változik. Csak az értékelés és egy link, soha véleményszöveg.
- **Az űrlap utáni visszajelzés hiánya** — ismert designdöntés, a sweep már rögzítette; szövegezéssel nem javítható.
- **Az impresszum, az adatvédelmi mondat, a panasz-békéltető szöveg** — érintetlen, jogi kötelezettség.
