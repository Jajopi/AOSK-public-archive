---
title: Tepelné rozšírenie spektrálnej čiary
year: 2022
round: DK
roundName: Domáce kolo
category: SŠ
type: teoria
typeName: Teória
label: Ú3
weight: 3003
hasSolution: true
source: ZAO:I_Zadania/04_FotoSpek/04_SS_DK.tex
years:
- '2022'
rounds:
- Domáce kolo
categories:
- SŠ
types:
- Teória
topics:
- Fotometria a spektroskopia
collection: ZAO
---

## Zadanie

Určte šírku $\Delta \lambda$ pre teplotné rozšírenie čiary K Ca II s vlnovou dĺžkou $\lambda = 393{,}4\,\mathrm{nm}$ pre fotosféry hviezd s teplotami $3000\,\mathrm{K}$, $6000\,\mathrm{K}$, $9000\,\mathrm{K}$. Diskutujte výsledok s ohľadom na význam teploty pre rozšírenie čiary. Ako ovplyvňuje šírku spektrálnych čiar rozdielna hmotnosť jednotlivých atómov, napr. vodíka, hélia, vápnika a železa?\
Relatívna atómová hmotnosť vápnika je $A_{\rm{Ca}}=40{,}078$.

<details class="solution">
<summary>Riešenie</summary>

Rozšírenie čiary sa vypočíta podľa vzorca 

$$
\Delta \lambda = \frac{2\lambda}{c}\sqrt{\frac{2kT}{m}} \, . \tag{1}
$$

 Potrebujeme vypočítať hmotnosť atómu vápnika. 

$$
m_{\rm{Ca}}=A_{\rm{Ca}}m_{\rm{u}}=40,078\cdot1{,}68 \cdot 10^{-27}=6{,}65 \cdot 10^{-26}\,\mathrm{kg} \, . \tag{2}
$$

 Zmena šírky čiary pre jednotlivé teploty je 

$$
\Delta \lambda_1 = \frac{2\cdot393{,}4 \cdot 10^{-9}}{2{,}99 \cdot 10^{8}}\sqrt{\frac{2\cdot1{,}38 \cdot 10^{-23}\cdot3000}{6{,}65 \cdot 10^{-26}}}=2{,}9 \cdot 10^{-12}\,\mathrm{m}=0{,}0029\,\mathrm{nm} \, , \tag{3}
$$

 

$$
\Delta \lambda_2 = \frac{2\cdot393{,}4 \cdot 10^{-9}}{2{,}99 \cdot 10^{8}}\sqrt{\frac{2\cdot1{,}38 \cdot 10^{-23}\cdot6000}{6{,}65 \cdot 10^{-26}}}=4{,}2 \cdot 10^{-12}\,\mathrm{m}=0{,}0042\,\mathrm{nm} \, , \tag{4}
$$

 

$$
\Delta \lambda_1 = \frac{2\cdot393{,}4 \cdot 10^{-9}}{2{,}99 \cdot 10^{8}}\sqrt{\frac{2\cdot1{,}38 \cdot 10^{-23}\cdot9000}{6{,}65 \cdot 10^{-26}}}=5{,}1 \cdot 10^{-12}\,\mathrm{m}=0{,}0051\,\mathrm{nm} \, . \tag{5}
$$

</details>
