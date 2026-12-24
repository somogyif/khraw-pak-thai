# Hol tart ez a projekt

**Frissítve:** 2026-12-24 · Ezt a fájlt bármelyik session olvassa el először.

## Egy mondatban

A repóban minden kész és zöld, de **a javítások 2026-11-15 óta nincsenek kiküldve**,
ezért élesben 110 napja törött az angol oldal 48 étlapfotó-nagyítása.

## A három nyitott tétel, fontossági sorrendben

### 1. A push — ez old meg mindent, és Ferenc írásos jóváhagyására vár

Két élő problémát szüntet meg egyszerre:

- **Törött nagyítás.** `https://khrawpakthai.com/en/assets/img/menu/spring-rolls.jpg` → **404**
  (mérve 2026-12-24). Az éles angol oldalon még a relatív `data-full` van. A javítás a
  repóban kész (`1c65e45`), csak nincs kint. Kezdete: 2026-09-05, azaz **110 nap**.
- **Régi e-mail a publikus történetben.** Az `origin/main` 41 commitja még a
  régi egyetemi e-mail-címet viszi. A helyi, átírt történetben **már csak**
  `285509427+somogyif@users.noreply.github.com` és a github-actions bot szerepel,
  vagyis a push a globális 10. szabályt is teljesíti.

**Mit vinne ki:** 78 commit, force-push. Tartalmi változás az origin óta négy:
`1c65e45` lightbox-javítás, `dd2d005` + `c50a326` ellenőrzés-bővítés, `43768e7` javaslatfájl.
`PORTFOLIO-CASE-STUDY.md` követetlen, **nem** menne ki.

**Akadály:** a `gh` token scope-ja `gist, read:org, repo` — **nincs `workflow`**. Hat commit
érinti a `.github/workflows/` fájlokat, ezért a force-push visszautasításba futna.
Megoldás előbb: `gh auth refresh -h github.com -s workflow`, vagy a remote SSH-ra váltása.

**Backup megvan és ép:** `../khraw-pak-thai-backup-before-email-rewrite.git`
(78 commit, 41 a régi címmel). A `.git/filter-repo/` mappa igazolja, hogy az átírás
2026-11-16-án lefutott.

**Figyelem (globális 9. és 10. szabály):** force-push után a régi commitok SHA-val
elérhetők maradhatnak a GitHubon, és lehet másolat forkban, PR-hivatkozásban, Wayback
Machine-ben, Software Heritage-ben. Kitettség-leltár még **nem készült**.

### 2. Angol szövegjavaslatok — 76 tétel, 19 konyhakérdésre vár

`.claude/javaslatok/angol-szoveg-2026-11-15.md`. Négy független átnézés eredménye.
Egy részük tisztán nyelvi, azokhoz nem kell válasz; a többi olyat kérdez, amit csak a
konyha tud (szent vagy thai bazsalikom, kai-lan vagy brokkoli, a Panang ára, stb.).

### 3. Negyedéves sweep — esedékes, de NEM most

Utolsó: 2026-09-05 (`SWEEP-2026-09-05.md`), azaz 110 napja. A CLAUDE.md negyedévente kéri.
**Szándékosan elhalasztva:** legutóbb ~10 millió tokent vitt el és kétszer kimerítette a
keretet, Ferencnek pedig több projektje fut egyszerre ugyanarra a keretre. Akkor fusson,
amikor nincs mellette párhuzamos munka.

## Amihez NEM kell hozzányúlni

- Mindkét tesztréteg zöld: **90** szöveges (`tests/audit.py`) + **72** böngészős
  (`tests/render-check.py`). Az audit 2026-12-24-én is zöld. A render-check futtatásához
  a `.venv` hiányzik (harmadszor tűnt el, lásd MISTAKES.md); visszaállítás:
  `python3 -m venv .venv && .venv/bin/pip install -r requirements-dev.txt && .venv/bin/playwright install chromium`
- `PORTFOLIO-CASE-STUDY.md` kész, követetlen. Ferenc dönti el, maradjon-e a publikus repóban.

## A következő lépés

Ferenc írásos jóváhagyása a pushra. Addig semmi nem megy ki.
