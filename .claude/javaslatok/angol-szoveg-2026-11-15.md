# Angol szöveg — javaslatok jóváhagyásra

**Dátum:** 2026-11-15 · **Állapot:** javaslat, semmi nincs alkalmazva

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

