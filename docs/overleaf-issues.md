# Issues found in the Overleaf projects

Found while building the archive (state of the sources from November 2026). The pipeline works around all of them,
but they should be fixed in Overleaf. Per-problem issues (missing solutions, figures, references) are
also listed live in the last column of the [overview on the home page](https://jajopi.github.io/AOSK-public-archive/#overview).

## AO 2024
- `\loadAllPriklady` lists folders with Java (texosquery) and cuts off a fixed 105/106 characters
  (`\drblyWarning`) – the JVM warning printed only on Overleaf. It breaks everywhere else;
  `tools/build_pdfs.py` patches it in its scratch copy.
- Per-round solution documents do not compile cleanly (1–6 errors each; Overleaf hides them).
- 7 overfull lines in the yearbook.

## AO 2025
- RK ZŠ P1 „Originálny názov“: placeholder title.
- DK ZŠ Hviezdny Mesiac: `\(` inside a formula.
- CK SŠ D2 Vzdialená galaxia (`52-Farebna-mapa`): web links written with `\hyperlink` (an internal anchor) instead of
  `\href`, so they do not work in the PDF (the import converts them).
- DK SŠ D1 Vera Rubin links the Science article through `sci-hub.se` (kept as is, by decision).
- Per-round solution documents fail to compile (2–11 errors each, no PDF).
- 7 overfull lines in the yearbook.

## AO 2026
- CK solutions: 15 errors ("Not in outer par mode").
- 14 overfull lines in the yearbook.

## ZAO (collection 2007–2023)
- Statement and solution titles differ in 7 files (they are paired by title); one title has `A0` instead of `AO`.
- Two problems have no „úloha N“ in the title (2015 CK SŠ „Identifikácia telies na oblohe“, 2021 CK SŠ „Praktická
  úloha“; the import gives them the first unused number, Ú7 and Ú6); 114 problems have no name at all (shown as „Úloha N“ – the
  sources contain no names for them, not even in the solution titles).
- 2016 DK SŠ Ú2 „Tepelné rozšírenie spektrálnej čiary“: the statement is titled „AO 2016, úloha 2, AO 2022“,
  the solution „AO 2016, úl. 2“ with an abbreviated name.
- 2009 DK SŠ Ú7 „Galileiho dedičstvo“: the solution is titled „AO 2007, úloha 7“ (the import pairs it by name).
- The solutions of 2007 CK SŠ Ú4 („Ako vidno na obrázku“) and 2021 CK SŠ Ú2 („Situácia je znázornená na
  obrázku“) refer to a figure that is not in the source; it is missing in the collection PDF on the AO website too.
- 9 problems are hidden in `\begin{comment}` blocks (e.g. the 2007 DK SŠ Ú4 eclipse practical); the import shows
  them anyway.
- Compared with the problem PDFs on the AO website (all years 2007–2023), the collection lacks or misnumbers some
  problems. They are patched by the hotfixes in [`fixes/`](../fixes/README.md) – remove each entry once fixed here:
  - problems reused in a later year without a mark in the title (9, e.g. 2022 DK SŠ Ú2–Ú4, 2023 DK SŠ Ú1);
    the reused galaxy problems (2018 DK SŠ Ú4, 2021 DK SŠ Ú3) had H0 = 50 / 70 in their PDFs, ZAO uses 73,
  - wrong numbers: 2008 CK ZŠ „Zákrytová dvojhviezda“ (Ú4 → Ú1), 2014 CK ZŠ „Veľkonočná nedeľa“ (Ú4 → Ú2),
  - missing problems (statements transcribed from the PDFs, no solutions): 2007 DK ZŠ/SŠ Ú6 „Astronomická pomôcka“,
    2011 DK SŠ Ú1 „Meteoroid“, 2012 DK SŠ Ú5 „Biely trpaslík“, 2012 DK SŠ Ú6 „Oortov oblak“.
- 2007 DK ZŠ has two problems titled „úloha 4“: the practical „Obloha je rozdelená … na 88 súhvezdí“ (in the PDF) and
  the resolution problem about two points on Mars with a 60 cm objective (`05_OptikDek/05_ZS_DK.tex`). The Mars
  problem is in none of the PDFs on the AO website (2014 DK ZŠ Ú4 is a variant with a 10 m objective). It is most
  likely 2007 CK ZŠ Ú4: that number is missing in the collection (Ú1–3, 5–8) and the website has no 2007 CK ZŠ PDF.
  The import moves it there (hotfix in `fixes/zao.yaml`).
- 19 solutions are only the placeholder „Bude doplnené čoskoro.“ (mostly practical problems); the site shows
  „Riešenie chýba.“ (or the solution of the same problem used in another year).
- 2012 and 2013 DK SŠ Ú7: dead link `globeatnight.svetelneznecistenie.sk/category/aktuality/` (the hotfix points it to
  `https://globeatnight.svetelneznecistenie.sk/#observation`).
- 2011 CK SŠ Ú4: `$` inside a formula.
- 15 unresolved references in the compiled PDF (probably statement↔solution links broken by the title mismatches).

## All projects
- Links without a scheme (`\url{www.aosk.eu/…}`) and an e-mail written as `\url{zbierka@aosk.sk}`
  (the import fixes them).
