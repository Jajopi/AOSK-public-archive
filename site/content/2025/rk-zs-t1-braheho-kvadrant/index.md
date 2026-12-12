---
title: Braheho kvadrant
year: 2025
round: RK
roundName: Regionálne kolo
category: ZŠ
type: teoria
typeName: Teória
label: T1
weight: 1001
points: '40'
authors:
- Samuel Buranský
hasSolution: true
source: 2025:2-RK/0-ZS/02-Braheho-kvadrant/00-zadanie.tex
years:
- '2025'
rounds:
- Regionálne kolo
categories:
- ZŠ
types:
- Teória
topics:
- Geometria a čas
---

## Zadanie

Akú najväčšiu chybu mohol spraviť Tycho Brahe pri meraní uhlov svojím kvadrantom, ak polomer kvadrantu bol $2\,\mathrm{m}$ a najmenší dielik na jeho obvode mal $0{,}5\,\mathrm{mm}$. Z historických záznamov vieme, že Brahe dokázal dosiahnuť aj väčšiu presnosť. Skúste vysvetliť, ako je to možné.

<details class="solution">
<summary>Riešenie</summary>

Na to, aká je maximálna chyba kvadrantu, môžeme prísť analógiou s bežným pravítkom. Ak by sme pri bežnom pravítku, ktorého jeden dielik má $1\,\mathrm{mm}$, zmerali vzdialenosť na celé milimetre, tak by najväčšia možná chyba bola $0{,}5\,\mathrm{mm}$, čo je polovica najmenšieho dielika.

Obdobne to bude platiť pre kvadrant, ktorého dielik má $d = 0{,}5\,\mathrm{mm}$, a teda polovica jeho najmenšieho dielika je $d/2 = 0{,}25\,\mathrm{mm}$. Túto chybu je ale nutné previesť na uhlovú mieru. Jedna z možností na určenie uhla je, že dĺžka kružnicového oblúka zodpovedá hľadanému uhlu a obvod celej kružnice zodpovedá uhlu $360^{\circ}$. Pri zapísaní matematicky 

$$
\frac{\Delta}{360^{\circ}} = \frac{d/2}{2 \pi R} \,, \tag{1}
$$

 kde $R$ je polomer kružnice (kvadrantu). Hľadaný uhol $\Delta$ teda dostaneme ako 

$$
\Delta = \frac{d/2}{2 \pi R} \cdot 360^{\circ} = \frac{0,25}{2 \pi \cdot 2000} \cdot 360^{\circ} \approx 26'' \,. \tag{2}
$$

Zlepšiť presnosť takéhoto merania je možné opakovaným meraním.

</details>

<details class="solution comment">
<summary>Komentár autora</summary>

Tycho Brahe je právom považovaný za najlepšieho pozorovateľa oblohy pred vynájdením ďalekohľadu. Dokázal to najmä vďaka svojej precíznosti a dômyselným prístrojom.

</details>
