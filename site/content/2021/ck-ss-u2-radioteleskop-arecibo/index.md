---
title: Rádioteleskop Arecibo
year: 2021
round: CK
roundName: Celoštátne kolo
category: SŠ
type: teoria
typeName: Teória
label: Ú2
weight: 5020
hasSolution: true
source: ZAO:I_Zadania/08_Rozsiahle/08_SS_FI.tex
years:
- '2021'
rounds:
- Celoštátne kolo
categories:
- SŠ
types:
- Teória
topics:
- Fotometria a spektroskopia
- Nebeská mechanika
- Optika a detektory
- Rozsiahle príklady
collection: ZAO
---

## Zadanie

Rádioteleskop Arecibo bol až do roku 2016 najväčším rádioteleskopom na svete. Počas 57 rokov svojej existencie bolo vďaka nemu uskutočnených množstvo objavov v blízkom i ďalekom vesmíre. Po tom, čo bol teleskop poškodený hurikánom a viacerými zemetraseniami, bolo definitívne rozhodnuté, že je potrebné ho rozobrať a ukončiť jeho prevádzku. Predtým, než sa s tým vôbec začalo, ale praskli zvyšné upevňovacie laná držiace plošinu zavesenú nad ohniskom teleskopu a jej pád ho už definitívne zničil.

<ol type="a">

<li>

Rádioteleskop Arecibo pozoroval vo frekvenciách $300\,\mathrm{MHz}$ až $10\,\mathrm{GHz}$. Akú najlepšiu rozlišovaciu schopnosť mohol teoreticky dosiahnuť, ak bol jeho priemer $305\,\mathrm{m}$?

</li>

</ol>

Jedným z jeho prvých objavov bola nová hodnota rotačnej periódy Merkúra. Predtým si vedci mysleli, že rotačná doba Merkúra je zhodná s jeho obežnou dobou okolo Slnka, ktorá je 88 dní. Prístroj dokázal okrem prijímania rádiových vĺn aj vysielať. Pri meraní rotačnej doby Merkúra vyslal k planéte signál s frekvenciou $430\,\mathrm{MHz}$ a zachytil ho po odraze od Merkúra.

<ol type="a" start="2">

<li>

Časť signálu odrazená od stredu disku Merkúra sa vrátila o $16{,}3\,\mathrm{ms}$ skôr ako časť signálu odrazená od okraja disku Merkúra. Odrazený signál už nemal len jednu frekvenciu, ale kvôli rotácii Merkúra sa jeho frekvencia pohybovala v rozsahu $430\,\mathrm{MHz}$ $\pm$ $4{,}3\,\mathrm{Hz}$. Najnižšia a najvyššia odrazená frekvencia zodpovedajú odrazu od okraja disku planéty, teda miest, kde je rotačná rýchlosť v smere/proti smeru spojnice Zem – Merkúr. Na základe týchto údajov určite rotačnú periódu Merkúra. Vplyv pohybu Merkúra a Zeme okolo Slnka je už z údajov odstránený, netreba ho teda uvažovať.

</li>

</ol>

Ďalším významným objaveným objektom bol prvý známy binárny pulzar PSR B1913+16. Systém sa nachádza v súhvezdí Orol približne $21\,000$ svetelných rokov od Zeme. Perióda obehu oboch neutrónových hviezd je $7{,}75\,\mathrm{h}$, počas obehu je ich najmenšia vzájomná vzdialenosť $1{,}1\,\mathit{R}_\Sun$ a najväčšia vzájomná vzdialenosť je $4{,}8\,\mathit{R}_\Sun$.

<ol type="a" start="3">

<li>

Ukázalo sa, že v dôsledku vyžarovania gravitačných vĺn a teda strát energie sa perióda obehu systému skracuje o $76{,}5\,\mu\mathrm{s}$ za rok. O koľko sa za rok skráti veľká polos systému? Pri výpočte môžu byť užitočné vzťahy: 

$$
\left(1-\frac{x}{y}\right)^2 \approx 1-\frac{2x}{y} \, ,
$$

 

$$
\left(1-\frac{x}{y}\right)^3 \approx 1-\frac{3x}{y} \, ,
$$

 platiace pre $x \ll y$.

</li>

</ol>

V roku 1974 bola z Areciba smerom k hviezdokope M13 (súradnice: $\alpha_{M13} = 16^{\mathrm{h}}\,41^{\mathrm{min}}\,42^{\mathrm{s}}$, $\delta_{M13} = 36^{\circ}\,27'\,41''$) vyslaná jednoduchá správa popisujúca život na Zemi. Signál bol vysielaný na frekvencii $2380\,\mathrm{MHz}$ s výkonom $450\,\mathrm{kW}$. Predpokladajte, že šírka frekvenčného pásma signálu bola $10\,\mathrm{Hz}$.

<ol type="a" start="4">

<li>

Vlastný pohyb hviezdokopy M13 v rektascenzii je $\mu_\alpha = 3{,}18 \cdot 10^{-3}\,''\,{\mathrm{rok}}^{-1}$ a v deklinácii $\mu_\delta = 2{,}56 \cdot 10^{-3}\,''\,{\mathrm{rok}}^{-1}$, uhlový priemer hviezdokopy je $33'$. Signálu potrvá približne $22\,000$ rokov, kým sa k nej dostane. Zasiahne vtedy signál ešte nejakú časť hviezdokopy? Predpokladajte, že signál je vysielaný do veľmi malého priestorového uhla zanedbateľného voči uhlovému priemeru hviezdokopy a bol namierený do stredu hviezdokopy.

</li>

<li>

Dokázali by prípadní mimozemšťania žijúci v hviezdokope zachytiť tento signál, ak ich prístroje sú schopné detegovať žiarenie so spektrálnou intenzitou minimálne $1\,\mathrm{mJy}$? Signál je zo Zeme vysielaný do priestorového uhla $2{,}4 \cdot 10^{-9}\,\mathrm{sr}$.

</li>

</ol>

<details class="solution">
<summary>Riešenie</summary>

<ol type="a">

<li>

Najlepšiu rozlišovaciu schopnosť dosiahneme pre minimálnu vlnovú dĺžku, teda pre maximálnu frekvenciu

</li>

</ol>

$$
\lambda_{\min}=\frac{c}{f_\textrm{max}} \, , \tag{1}
$$

 

$$
\theta=1,22\frac{\lambda_\textrm{min}}{D}=1,22\frac{c}{Df_\textrm{max}}=1,22\cdot\frac{2{,}9979 \cdot 10^{8}}{305\cdot10 \cdot 10^{9}}=1{,}2 \cdot 10^{-4}\,\mathrm{rad}=25'' \, . \tag{2}
$$

<ol type="a" start="2">

<li>

Situácia je znázornená na obrázku. Oneskorenie signálu odrazeného od okrajových častí Merkúra bolo spôsobené tým, že signál musel prejsť dlhšiu dráhu. Oproti signálu odrazenému od stredu disku prešiel navyše dráhu $2R_{\Me}$, preto platí

</li>

</ol>

$$
2R_{\Me}=tc \, . \tag{3}
$$

 Frekvenčný posun je spôsobený odrazom od okrajových častí Merkúra, ktoré sa pohybujú rýchlosťou $v_\textrm{rot}$ smerom od resp. ku pozorovateľovi na Zemi. Strednú frekvenciu si označíme $f_0$, maximálnu a minimálnu frekvenciu $f_1>f_0$ a $f_2<f_1$. Pre signál odrazený od okrajových častí Merkúra platia vzťahy 

$$
\frac{v}{c}=\frac{\lambda-\lambda_0}{\lambda_0}=\frac{\frac{1}{f}-\frac{1}{f_0}}{\frac{1}{f_0}}=\frac{f_0-f}{f_0}=\frac{f_0}{f}-1 \, , \tag{4}
$$

 

$$
\left(\frac{f_0}{f_1}-1\right)c=-v_\textrm{rot} \, , \tag{5}
$$

 

$$
\left(\frac{f_0}{f_2}-1\right)c=v_\textrm{rot} \, . \tag{6}
$$

 Tieto dve rovnice odčítame a vyjadríme rotačnú rýchlosť Merkúra 

$$
2v_\textrm{rot}=\left(\frac{f_0}{f_2}-1-\frac{f_0}{f_1}+1\right)c \, , \tag{7}
$$

 

$$
v_\textrm{rot}=\frac{f_1-f_2}{f_1f_2}\frac{f_0c}{2}\approx\frac{\Delta f}{2f_0}c \, . \tag{8}
$$

 V menovateli sme využili, že platí $f_1\approx f_2\approx f_0$. V čitateli toto priblíženie nemôžeme použiť, lebo by sme dostali nulu. Rotačná perióda Merkúra je 

$$
P_\textrm{rot}=\frac{2\pi R_{\Me}}{v_\textrm{rot}}=\frac{2\pi tc}{2}\frac{2f_0}{\Delta f c}=\frac{2\pi tf_0}{\Delta f}=\frac{2\pi\cdot16{,}3 \cdot 10^{-3}\cdot430 \cdot 10^{6}}{2\cdot4,3}=5{,}12 \cdot 10^{6}\,\mathrm{s}=59\,\mathrm{dní} \, . \tag{9}
$$

<ol type="a" start="3">

<li>

Napíšeme si 3. Keplerov zákon na začiatku a po uplynutí 1 roku. Zmenu periódy označíme $\Delta P$ a zmenu veľkej polosi $\Delta a$

</li>

</ol>

$$
P^2=\frac{4\pi^2a^3}{G(M_1+M_2)} \, , \tag{10}
$$

 

$$
(P-\Delta P)^2=\frac{4\pi^2(a-\Delta a)^3}{G(M_1+M_2)} \, . \tag{11}
$$

 Zmena periódy je oveľa menšia ako samotná perióda, môžeme preto očakávať, že aj zmena veľkej polosi bude malá voči jej pôvodnej hodnote. Rovnice navzájom podelíme a využijeme aproximácie uvedené v zadaní 

$$
\left(\frac{P-\Delta P}{P}\right)^2=\left(\frac{a-\Delta a}{a}\right)^3 \, , \tag{12}
$$

 

$$
\left(1-\frac{\Delta P}{P}\right)^2=\left(1-\frac{\Delta a}{a}\right)^3 \, , \tag{13}
$$

 

$$
1-2\frac{\Delta P}{P}\approx 1-3\frac{\Delta a}{a} \, . \tag{14}
$$

 Pôvodná veľká polos bola 

$$
a=\frac{1,1+4,8}{2}=2{,}95\,\mathit{R}_\Sun \, . \tag{15}
$$

 Veľká polos sa skráti o 

$$
\Delta a=\frac{2}{3}\frac{a}{P}\Delta P=\frac{2}{3}\frac{2,95\cdot6{,}955 \cdot 10^{8}}{7,75\cdot3600}\cdot76{,}5 \cdot 10^{-6}=3{,}8\,\mathrm{m} \, . \tag{16}
$$

 Ku rovnakému výsledku by sme sa dostali, ak by sme namiesto aproximácie využili derivácie 

$$
\frac{\textrm{d}a}{\textrm{d}P}=\frac{\textrm{d}a}{\textrm{d}a^3}\frac{\textrm{d}a^3}{\textrm{d}P}=\frac{1}{\frac{\textrm{d}a^3}{\textrm{d}a}}\frac{\textrm{d}a^3}{\textrm{d}P}=\frac{1}{3a^2}\cdot2P\frac{G(M_1+M_2)}{4\pi^2} \, , \tag{17}
$$

 

$$
\frac{\textrm{d}a}{\textrm{d}P}=\frac{2}{3}\frac{a}{P} \, , \tag{18}
$$

 

$$
\Delta a=\frac{2}{3}\frac{a}{P}\Delta P \, . \tag{19}
$$

<ol type="a" start="4">

<li>

Celkový vlastný pohyb hviezdokopy je (pohyb v rektascenzii je potrebné korigovať na deklináciu hviezdokopy)

</li>

</ol>

$$
\mu=\sqrt{(\mu_{\alpha}\cos \delta)^2+\mu_{\delta}^2} \, . \tag{20}
$$

 Za $22\,000$ rokov sa hviezdokopa na oblohe pohne o uhol 

$$
\beta=\mu t=\sqrt{(3{,}18 \cdot 10^{-3}\cdot\cos (36^{\circ}\,27'\,41''))^2+(2{,}56 \cdot 10^{-3})^2}\cdot22\,000=79{,}6''\ll 33' \, . \tag{21}
$$

 Hviezdokopa sa pohne o oveľa menší uhol, než je jej uhlový rozmer, signál ju preto určite ešte zasiahne.

<ol type="a" start="5">

<li>

Signál zo Zeme dopadá vo vzdialenosti $r=22\,000\,\mathrm{ly}$ na plochu

</li>

</ol>

$$
S=\Omega r^2 \, . \tag{22}
$$

 Spektrálna intenzita signálu je 

$$
B=\frac{P}{S\Delta f}=\frac{P}{\Omega r^2 \Delta f} \, . \tag{23}
$$

 

$$
B=\frac{450 \cdot 10^{3}}{2{,}4 \cdot 10^{-9}\cdot(22\,000\cdot9{,}461 \cdot 10^{15})^2\cdot10}=4{,}33 \cdot 10^{-28}\,\mathrm{W}\,{\mathrm{m}}^{-2}\,{\mathrm{Hz}}^{-1}=43\,\mathrm{mJy}>1\,\mathrm{mJy} \, . \tag{24}
$$

 Signál by boli schopní zachytiť.

</details>
