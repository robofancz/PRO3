dům plyn kotel, 

termona 14kw atmosferickej(ne kondenzační)

cca 20 let 

chce vědět proč je velká spotřeba (klient je retard a topí bez pauzy) v čase jak moc žere, na klk procent zrovna jede, jestli je zapnutej, kam topí





Atmosférové kotle THERM řady CX a TLX (vybavené automatikou řady HDIMS nebo příslušnou řídicí deskou Thermona) standardně neposkytují žádné digitální datové rozhraní (např. OpenTherm nebo Modbus), ze kterého by šlo přímo vyčítat okamžitý výkon kotle v procentech nebo přesný stav režimu.



Všechny tyto informace však lze do Home Assistanta dostat pomocí \*\*nepřímého měření\*\* a sledování stavu jednotlivých komponent.



\---



\## 1. Jak zjistit jednotlivé hodnoty



\* \*\*Co zrovna vyhřívá (Topení vs. Teplá užitková voda):\*\*

Kotel rozlišuje režimy podle stavu \*\*trojcestného ventilu\*\* a \*\*snímače průtoku TUV\*\* (spínače průtoku). Režim zjistíte sledováním teplot na výstupních trubkách (topný okruh vs. okruh TUV) nebo snímáním stavu spínače průtoku TUV.

\* \*\*Jestli je zapnutý (běží hořák):\*\*

Detekuje se buď optickým snímačem plamene na okénku spalovací komory, snímáním proudu/napětí na plynovém ventilu, nebo skokovým nárůstem teploty na výstupu z kotle.

\* \*\*Kolik zrovna žere plynu \& Na kolik procent jede:\*\*

Klasické atmosférové kotle Thermona spínají plynový ventil (zapnuto/vypnuto) a modulují plamen řízením proudu na cívce plynového ventilu. Okamžitou spotřebu plynu a relativní výkon nejspolehlivěji změříte \*\*přímým odečítáním plynoměru\*\* v reálném čase. Podělením okamžitého průtoku maximálním jmenovitým příkonem kotle (cca 14 kW) získáte i aktuální výkon v procentech.



\---



\## 2. Seznam potřebných součástek pro Home Assistant



Pro propojení s Home Assistantem je ideální použít platformu \*\*ESP Home\*\* na vývojových deskách ESP32 / ESP8266, které všechna data posílají přes Wi-Fi.



\### A. Měření spotřeby plynu a výkonu (Základní prvek)



\* \*\*Snímač impulsů pro plynoměr (případně optický/magnetický senzor):\*\*

\* \*Snímač podle typu plynoměru:\* Většina plynoměrů (Elster, BK-G, Metrix) má v sobě magnet na ciferníku a přípravu pro jazýčkový kontakt (Reed switch, např. snímač IN-Z61 nebo univerzální magnetický senzor LJ12A3).

\* \*Alternativně:\* Modul s kamerou \*\*ESP32-CAM (projekt AI-on-the-edge-device)\*\*, který vizuálně čte ciferník plynoměru a posílá přesné číslo přímo do HA bez zásahu do plynoměru.





\* \*\*Řídicí deska ESP32 / ESP8266 (np. NodeMCU / ESP32 Wroom):\*\*

\* Počítá impulsy z plynoměru a přepočítává je na m³/h, kW a % vytížení.







\### B. Zjištění režimu (Topení vs. TUV) a stavu plamene



\* \*\*Teplotní čidla DS18B20 (příložná na trubky):\*\*

\* \*Počet:\* 3 až 4 kusy (Výstup topení, Vratka topení, Výstup TUV, případně Vstup studené vody).

\* \*Montáž:\* Příložně na měděné/kovové trubky pod kotlem pomocí stahovacích pásek a teplovodivé pasty, obalené izolací.

\* \*Funkce:\* Rychlý nárůst teploty na trubce TUV okamžitě hlásí ohřev vody; nárůst na trubce topení hlásí topení do radiátorů/podlahy.





\* \*\*Optický snímač plamene / LDR fotorezistor (nebo proudový senzor na plynový ventil):\*\*

\* LDR senzor upevněný k průzoru spalovací komory (zaznamená světlo plamene = kotel hoří).

\* \*Alternativně:\* Optočlenový modul pro detekci 230V AC napětí na cívce plynového ventilu (zda řídicí deska poslala signál k otevření plynu).







\### C. Inteligentní termostat a řízení (Volitelné)



\* \*\*Spínací reléový modul (Dry contact):\*\*

\* Pro vzdálené spínání kotle přes HA na svorkách pro pokojový termostat (potenciálově volný kontakt).







\---



\---



\## 3. Jak to propojit v Home Assistantu



1\. \*\*ESP Home firmware:\*\* Nahrajete do ESP32 desky. Do konfigurace přidáte senzor typu `pulse\_counter` pro plynoměr a `dallas` pro teplotní čidla DS18B20.

2\. \*\*Přepočet na výkon v HA:\*\*

V Home Assistantu vytvoříte pomocný senzor (Template Sensor), který přepočítá m³/h na kW (1 m³ zemního plynu ≈ 10,5 kWh).



$$\\text{Výkon v \\%} = \\left( \\frac{\\text{Aktuální příkon v kW}}{\\text{Maximální příkon kotle (14 kW)}} \\right) \\times 100$$





3\. \*\*Detekce stavu:\*\* Pomocí šablony v HA nastavíte pravidlo:

\* Pokud \*Plamen = ZAP\* a \*Teplota TUV roste\* $\\rightarrow$ \*\*Vyhřívá TUV\*\*.

\* Pokud \*Plamen = ZAP\* a \*Teplota TUV stagnuje / roste Topná voda\* $\\rightarrow$ \*\*Topí do domu\*\*.

\* Pokud \*Plamen = VYP\* $\\rightarrow$ \*\*Standby / Vypnuto\*\*.





Cena za realizaci takového měření a napojení starého atmosferického kotle Thermona (cca 14 kW) do Home Assistanta se skládá ze **součástek (materiálu)** a **práce**.

Protože jde o 20 let starý kotel, je potřeba vše řešit bezpečně, ideálně formou **neinvazivních snímačů** (příložná čidla, optické snímání nebo externí čtení plynoměru), aby se nezasahovalo do plynové armatury pod 230V, což by u starého zařízení bez revize certifikace nedávalo smysl.

---

### 1. Orientační přehled nákladů na materiál

| Položka / Komponenta | Popis | Odhadovaná cena (Kč) |
| --- | --- | --- |
| **ESP32 vývojová deska** | Hlavní jednotka s Wi-Fi (např. ESP32 NodeMCU) | 150 – 250 Kč |
| **Snímání plynoměru** | Buď originální pulzní snímač (Reed kontakt), nebo ESP32-CAM (AI-on-the-edge) | 200 – 600 Kč |
| **Teplotní čidla (DS18B20)** | 3–4 ks příložných čidel s kabelem a pouzdrem | 150 – 300 Kč |
| **Optický snímač / LDR** | Pro detekci plamene skrz průzor kotle (nebo optočlen na ventil) | 50 – 150 Kč |
| **Zdroj, krabička, svorkovnice** | 5V USB zdroj, plastová krabička na DIN lištu/stěnu, drobná kabeláž | 200 – 400 Kč |
| **CELKEM MATERIÁL** |  | **cca 750 – 1 700 Kč** |

---

### 2. Náklady na práci (instalace a nastavení)

* **Svépomocí (pokud to děláte vy):** **0 Kč** (časová náročnost cca 3 až 5 hodin – zapojení kabelů, flashování ESPHome, nastavení šablon v Home Assistantu).
* **Odborná / řemeslná instalace (chytrý elektrikář / integrátor):**
* Fyzická instalace čidel na potrubí, úprava kolem plynoměru a zapojení krabičky zabere cca 2–3 hodiny.
* S hodinovou sazbou techniků a nastavením HA se cena obvykle pohybuje v rozmezí **2 000 – 4 500 Kč** (dle dojezdu a složitosti).



celkem cena 80k





esphome:

&#x20; name: plynomer-teplota

&#x20; friendly\_name: Plynoměr a teplota



esp32:

&#x20; board: esp32dev



wifi:

&#x20; ssid: "Vase\_WiFi\_SSID"

&#x20; password: "Vase\_WiFi\_Heslo"



&#x20; ap:

&#x20;   ssid: "Plynomer-Fallback Hotspot"

&#x20;   password: "fallback\_heslo"



captive\_portal:



logger:



api:

&#x20; encryption:

&#x20;   key: "Zde\_vlozte\_nahodny\_klic\_pro\_api"



ota:

&#x20; password: "ota\_heslo"



\# Konfigurace 1-Wire sběrnice pro DS18B20 čidla

dallas:

&#x20; - pin: GPIO23  # Zvolte pin, na který máte připojeno datové čidlo DS18B20



sensor:

&#x20; # Teplotní čidla DS18B20

&#x20; - platform: dallas

&#x20;   address: 0x1234567890ABCDEF  # Zde uveďte reálnou adresu vašeho 1. čidla

&#x20;   name: "Teplota plynu"

&#x20;   filters:

&#x20;     - sliding\_window\_moving\_average:

&#x20;         window\_size: 15

&#x20;         send\_every: 15



&#x20; # Můžete přidat další čidla DS18B20 na stejnou sběrnici:

&#x20; # - platform: dallas

&#x20; #   address: 0xFEDCBA0987654321

&#x20; #   name: "Teplota okolí"



&#x20; # Počítadlo impulzů z plynoměru (např. reed kontakt / snímač impulzů)

&#x20; - platform: pulse\_counter

&#x20;   pin:

&#x20;     number: GPIO21

&#x20;     mode:

&#x20;       input: true

&#x20;       pullup: true

&#x20;   name: "Plynoměr - okamžitý průtok"

&#x20;   unit\_of\_measurement: "m³/min"

&#x20;   icon: "mdi:fire"

&#x20;   accuracy\_decimals: 3

&#x20;   # Přepočet z impulzů za minutu na m³/min (např. 1 impulz = 0.01 m3 -> vydělit 100)

&#x20;   filters:

&#x20;     - multiply: 0.01

&#x20;   update\_interval: 60s



&#x20; # Celková spotřeba jako počítadlo (total\_increasing)

&#x20; - platform: pulse\_counter

&#x20;   pin:

&#x20;     number: GPIO21

&#x20;     mode:

&#x20;       input: true

&#x20;       pullup: true

&#x20;   name: "Plynoměr - celkem"

&#x20;   unit\_of\_measurement: "m³"

&#x20;   icon: "mdi:counter"

&#x20;   accuracy\_decimals: 2

&#x20;   filters:

&#x20;     - multiply: 0.01

&#x20;   device\_class: gas

&#x20;   state\_class: total\_increasing

&#x20;   filters\_internal:

&#x20;     - filter\_out: nan

