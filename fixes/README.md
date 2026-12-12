# Hotfixes not yet applied in Overleaf

The import (`tools/aosk/fixes.py`) applies these on top of the Overleaf sources of the ZAO collection
(`sources/ZAO`). They come from the problem PDFs on the
[AO website](https://www.astronomickaolympiada.sk/ulohy/archiv-uloh/), which list problems that the collection
lacks or numbers differently:

- `zao.yaml` – problems reused in a later year without a mark in ZAO (copied), wrong problem numbers, problems
  missing from ZAO, and text replacements (dead links),
- `problems/*.tex` – statements of the missing problems, transcribed from those PDFs (no solutions exist).

Once a fix is made in Overleaf, delete its entry (and file). The import reports entries that are no longer needed.
