---
title: Röntgenová hviezda
year: 2025
round: DK
roundName: Domáce kolo
category: SŠ
type: teoria
typeName: Teória
label: T1
weight: 3001
points: '50'
authors:
- Samuel Amrich
hasSolution: true
source: 2025:1-DK/1-SS/01-Rentgenova-hviezda/00-zadanie.tex
years:
- '2025'
rounds:
- Domáce kolo
categories:
- SŠ
types:
- Teória
topics:
- Fotometria a spektroskopia
---

## Zadanie

Obdobia silnej slnečnej aktivity sa prejavujú mimo iného aj slnečnými erupciami (v angl. *solar flares*). Tie sa zvyknú označovať písmenami A, B, C, M, X, podľa intenzity. Pričom najjasnejšie erupcie typu X, ktoré nie sú až tak výnimočné, dokážu vytvoriť tok v röntgenovej oblasti elektromagnetického spektra na úrovni $F=10^{-4}\,\mathrm{W}\,{\mathrm{m}}^{-2}$.

Táto hodnota však môže byť mierne náročná na predstavu. Preto si ju prevedieme na niečo astronomickému oku bližšie. Predstavte si, že celý tento tok $F$ by k nám prichádzal vo vizuálnej oblasti od vzdialenej hypotetickej hviezdy. Akú by mala táto hviezda magnitúdu? Môže sa vám hodiť, že Vega má magnitúdu $m_{Vega}=0\,\mathrm{mag}$ a vo vizuálnej oblasti z nej zachytávame tok $F_{Vega}=2{,}5 \cdot 10^{-8}\,\mathrm{W}\,{\mathrm{m}}^{-2}$.

<details class="solution">
<summary>Riešenie</summary>

Úloha je vskutku priamočiara. Keďže riešime úlohu s magnitúdami, napíšeme si Pogsonovu rovnicu 

$$
m_1-m_2=-2,5\log{\left(  \frac{F_1}{F_2} \right)}  \, . \tag{1}
$$

 Pre náš prípad vieme jednoducho do tejto rovnice dosadiť 

$$
m-m_{Vega}=-2,5\log{\left(  \frac{F}{F_{Vega}} \right)}  \, . \tag{2}
$$

 Po dosadení reálnych hodnôt získame výsledok $m\approx -9\,\mathrm{mag}$. Prekvapivé môže byť, koľko energie sa počas slnečnej erupcie vyžiari čisto len v röntgenovej oblasti.

</details>

<details class="solution comment">
<summary>Komentár autora</summary>

Úloha predstavuje ozajstné elementy práce s magnitúdami. Jedinou zaujímavosťou je finálny číselný výsledok, ktorý môže byť značne prekvapivý, i keď už na prvý pohľad na čísla v zadaní odhadnuteľný.

</details>
