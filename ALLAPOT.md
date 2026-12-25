# Hol tart ez a projekt

**Frissítve:** 2026-12-25 · Ezt a fájlt bármelyik session olvassa el először.

## Egy mondatban

A 79 commit **2026-12-25-én kiment** (force-push, Ferenc írásos jóváhagyásával), az éles
oldal 111 nap után újra működik, a **CI visszakapcsolva és mind a 162 ellenőrzés zöld
az éles oldalon**. A régi e-mail-cím SHA-val még lekérhető a GitHubról; a törlési kérést
**Ferenc 2026-12-25-én elküldte** a `privacy@github.com` címre. **Válaszra várunk.**

## Amit a push megoldott (mérve 2026-12-25-én)

- **A nagyító javítva élesben.** Az angol oldal `data-full` attribútumai mind
  gyökérrelatívak, **0 relatív helyi útvonal** maradt, és hat mintavételezett kép
  mind `HTTP 200`. Korábban: 48 kép 404-gyel, 2026-09-05 óta, azaz **111 napig**.
- **Az `origin/main` tiszta.** 0 commit a régi egyetemi címmel; szerzőként csak
  `285509427+somogyif@users.noreply.github.com` és a github-actions bot.
  A helyi `main` és az `origin/main` megegyezik.
- A `workflow` token-scope **megvolt** a pushkor, tehát az a korábbi akadály nem állt fenn.

## Ami ma megoldódott, és ami nem

### ~~1. A CI~~ — MEGOLDVA 2026-12-25-én

A GitHub `disabled_inactivity` állapotba tette az `Audit` workflow-t, ezért a pushra
nulla ellenőrzés futott. Visszakapcsolva (`actions/workflows/audit.yml/enable`), és
`workflow_dispatch`-csel le is futtatva — a futás **mindhárom jobja zöld**
(id `51752030973`):

| Job | Eredmény |
|---|---|
| Statikus audit | **90/90** |
| Renderelési ellenőrzés (repó) | **72/72** |
| Élő oldal ellenőrzése | `live-check.sh` + **72/72 a production ellen** |

Az éles futásban zöld `a nagyított kép be is tölt, nem 404` **mindkét nyelven** — ez az
az ellenőrzés, amely a 111 napos hibát megfogta volna.

A `reviews.yml` szándékosan marad `disabled_manually` állapotban (CLAUDE.md 7. szabály).

**Lokális render-check:** a `.venv` megvan, de a Chromium hiányzik belőle. Pótlás
Ferenc engedélyével: `.venv/bin/playwright install chromium`. A CI enélkül is lefedi.

### 2. Kitettség-leltár a régi e-mail-címhez — részben kész, a fő tétel nyitott

Mérve 2026-12-25-én:

| Hol | Eredmény |
|---|---|
| `origin/main` története | **tiszta** (0 találat) |
| Régi commitok SHA-val a GitHubon | **MÉG ELÉRHETŐK** — 3 mintából 3 visszaadta a régi címet |
| A felülírt régi tip (`9abcabd`) | elérhető, de már noreply-szerzővel |
| Forkok | 0 |
| Pull requestek | 0 |
| Software Heritage | nincs archiválva |
| Wayback Machine | nincs mentés |

A force-push tehát **nem** szüntette meg a kitettséget: a GitHub megtartja az elérhetetlenné
vált commitokat. Ez pontosan a globális 10. szabály esete.

**Két korrekció, mindkettő utánanézésből, nem feltételezésből:**

1. Először azt írtam, hogy a megoldás GitHub Support-kérés a garbage collectionre. **Téves:**
   a Support kimondottan nem távolít el nem érzékeny adatot, és garbage collectiont egyik
   vonatkozó GitHub-politika sem ígér.
2. Utána azt írtam, hogy a https://github.com/contact/privacy **űrlapot** kell kitölteni.
   Megnyitva kiderült: **nem űrlap**, csak súgóoldal, amely az `Other` opciónál a
   `privacy@github.com` címre irányít.

**Ami ténylegesen történt:** Ferenc 2026-12-25-én e-mailben elküldte a GDPR 17. cikk
szerinti törlési kérést a `privacy@github.com` címre. A levél szövege:
`GITHUB-ADATTORLESI-KERES.md` (követetlen, a régi címet nem tartalmazza).

**Határidő:** érdemi válasz jellemzően 30 napon belül, azaz **2027-01-24-ig**. Ha addig
nem jön, érdemes megsürgetni; elutasítás esetén az indokolás kötelező, és a NAIH-nál
panasz tehető. **Addig a backupot ne töröld.**

**Fontos arány:** a cím Ferenc saját egyetemi címe, nem titok és nem harmadik fél adata,
és csak a pontos SHA ismeretében kérhető le. Nem igényel pánikot, de lezárni csak a
Support-kéréssel lehet.

## Nyitott, de nem sürgős

- **Angol szövegjavaslatok:** 76 tétel a `.claude/javaslatok/angol-szoveg-2026-11-15.md`-ben,
  ebből 19 olyat kérdez, amit csak a konyha tud. A tisztán nyelvi rész válasz nélkül is mehet.
- **Negyedéves sweep:** utolsó 2026-09-05, azaz 111 napja. **Szándékosan elhalasztva:**
  legutóbb ~10 millió tokent vitt és kétszer kimerítette a keretet, Ferencnek pedig több
  projektje fut ugyanarra a keretre. Akkor fusson, amikor nincs mellette párhuzamos munka.
- `PORTFOLIO-CASE-STUDY.md` kész, **követetlen** — nem ment ki. Ferenc dönti el, maradjon-e
  a publikus repóban.

## Backup

`../khraw-pak-thai-backup-before-email-rewrite.git` — ép, 78 commit, 67 helyen a régi címmel.
**Ez az egyetlen hely, ahol a régi történet szándékosan megmarad.** Ne töröld, amíg a
Support-kérés le nem zárult.

## A következő lépés

**Nincs nyitott technikai tétel a projektben.** Egyetlen dolog fut: a GitHub válasza a
törlési kérésre, 2027-01-24-ig. Ha megjön, írd ide, mi lett az eredménye — ezzel zárható
le a kitettség-leltár.

A negyedéves sweep esedékes (utolsó: 2026-09-05), de akkor fusson, amikor nem verseng
más projekt ugyanazért a keretért.
