# Hol tart ez a projekt

**Frissítve:** 2026-12-25 · Ezt a fájlt bármelyik session olvassa el először.

## Egy mondatban

A 79 commit **2026-12-25-én kiment** (force-push, Ferenc írásos jóváhagyásával), az éles
oldal 111 nap után újra működik — de **a CI ki van kapcsolva**, és a régi e-mail-cím
**SHA-val még elérhető** a GitHubon.

## Amit a push megoldott (mérve 2026-12-25-én)

- **A nagyító javítva élesben.** Az angol oldal `data-full` attribútumai mind
  gyökérrelatívak, **0 relatív helyi útvonal** maradt, és hat mintavételezett kép
  mind `HTTP 200`. Korábban: 48 kép 404-gyel, 2026-09-05 óta, azaz **111 napig**.
- **Az `origin/main` tiszta.** 0 commit a régi egyetemi címmel; szerzőként csak
  `285509427+somogyif@users.noreply.github.com` és a github-actions bot.
  A helyi `main` és az `origin/main` megegyezik.
- A `workflow` token-scope **megvolt** a pushkor, tehát az a korábbi akadály nem állt fenn.

## A két nyitott tétel, fontossági sorrendben

### 1. A CI ki van kapcsolva — a pushra SEMMI nem futott le

A GitHub `disabled_inactivity` állapotba tette az `Audit` workflow-t, ezért a
2026-12-25-ös pushra **nulla** ellenőrzés futott (a `head_sha` lekérdezés 0 futást adott).
A `reviews.yml` szintén kikapcsolva (`disabled_manually`).

Ez közvetlenül sérti a CLAUDE.md 6. szabályát (mindkét tesztréteg fusson minden pushnál)
és a globális 9. szabályt (a hiba legyen hangos, ne néma). A **72 renderelési ellenőrzés
nem futott le** erre a változásra: sem a CI-ban, sem lokálisan.

- Visszakapcsolás: `gh api --method PUT repos/somogyif/khraw-pak-thai/actions/workflows/audit.yml/enable`
- Lokális futtatás akadálya: a `.venv` **megvan**, de a Chromium **hiányzik** belőle.
  Pótlás (letöltés, Ferenc engedélyével): `.venv/bin/playwright install chromium`
- Az `audit.py` lokálisan **90/90 zöld** (mérve 2026-12-25).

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
vált commitokat. Ez pontosan a globális 10. szabály esete. Megszüntetésük hivatalos útja a
GitHub Support kérése a garbage collectionre, vagy a repó újraépítése.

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

Ferenc döntése: (a) visszakapcsoljam-e a CI-t, (b) kérjük-e a GitHub Supportot a régi
commitok törlésére.
