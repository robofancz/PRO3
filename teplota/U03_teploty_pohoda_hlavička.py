'''
Název : Generování zpráv na základě teploty - vnořené podmíněné příkazy a parametrizace
Autor : Martin Doulík

Popis : Program vyžádá od uživatele zadání teploty a podle její velikosti vypíše 2 typy informací
         1) o pásmu teploty (teplé, nula, studené)
         2) teplé a studené pásmo se dělí na podpásma a pro každé se vypíše jeho označení a případně i doporučení pro chování

Zadání: Text původního zadání
         1)	Požádej o zadání teploty a na základě ní vypiš do několika řádků informaci o stavu prostředí (1.rádka – teplotní pásmo, 2. stav, 3. případné varování.
         2)	Ber hlavní rozdělení teploty na 3 pásma
            a.	Teplé pásmo (kladná teplota)
            b.	Nula stupňů (přidej varování POZOR a Hrozí námraza)
            c.	Studené pásmo
         3)	Pro teplé a studené pásmo vypiš na základě teplot stav a případně varování (POZOR <text>
            a.	Teplé   pásmo   0 až  18 => je chladno    => varování = dobře se obleč
            b.	Teplé   pásmo  18 až  25 => je pohoda     => varování = žádné
            c.	Teplé   pásmo  25 až  40 => je horko      => varování = nezapomeň na pití
            d.	Teplé   pásmo  40 až 100 => pekelné vedro => varování = vůbec nevycházej
            e.	Teplé   pásmo 100 a  víc => vaří se voda  => varování = vůbec nevycházej
            f.	Studené pásmo   0 až -10 => mrzne         => varování = nechoď bez čepice
            g.	Studené pásmo -10 a méně => arktida       => varování = vůbec nevycházej

Verze : 1.0 261204 = podle zadání, testování
Verze : 1.1 261211 = konec programu při zadání čísla 9, upravené výpisy pro jednotlivá roční období, doplněna kontrola, zda teplota odpovídá jinému ročnímu období
Verze : 1.2 261217 = zadání teploty je doplněna kontrola, zda teplota odpovídá jinému ročnímu období

Datum : 4.12.2026
'''
def teplota_pohoda():
   while True:
      obdobi = int(input("Zadej období (1 Jaro, 2 léto, 3 podzim, 4 zima, 9 konec): "))
      if obdobi == 9:
         break
      teplota = int(input("Zadej venkovní teplotu: "))
      match obdobi:
         case 1:
            if 7 <= teplota <= 15:
               print("Jaro, teplota je přívětivá")
            elif teplota < 7:
               print("Jaro, teplota je nepřívětivá, je pod ideálním pásmem pro toto roční období")
            else:
               print("Jaro, teplota je nepřívětivá, je nad ideálním pásmem pro toto roční období")
         case 2:
            if 18 <= teplota <= 22:
               print("Léto, teplota je přívětivá")
            elif teplota < 18:
               print("Léto, teplota je nepřívětivá, je pod ideálním pásmem pro toto roční období")
            else:
               print("Léto, teplota je nepřívětivá, je nad ideálním pásmem pro toto roční období")
         case 3:
            if 6 <= teplota <= 14:
               print("Podzim, teplota je přívětivá")
            elif teplota < 6:
               print("Podzim, teplota je nepřívětivá, je pod ideálním pásmem pro toto roční období")
            else:
               print("Podzim, teplota je nepřívětivá, je nad ideálním pásmem pro toto roční období")
         case 4:
            if 0 <= teplota <= 5:
               print("Zima, teplota je přívětivá")
            elif teplota < 0:
               print("Zima, teplota je nepřívětivá, je pod ideálním pásmem pro toto roční období")
            else:
               print("Zima, teplota je nepřívětivá, je nad ideálním pásmem pro toto roční období")
         case _:
            print("Neplatné období, zadej číslo 1–4.")
            continue

      # Kontrola, zda teplota odpovídá jinému ročnímu období
      jina_obdobi = []
      if obdobi != 1 and 7 <= teplota <= 15:
         jina_obdobi.append("jaro")
      if obdobi != 2 and 18 <= teplota <= 22:
         jina_obdobi.append("léto")
      if obdobi != 3 and 6 <= teplota <= 14:
         jina_obdobi.append("podzim")
      if obdobi != 4 and 0 <= teplota <= 5:
         jina_obdobi.append("zima")

      if jina_obdobi:
         print("Tato teplota by byla přívětivá pro: "+", ".join(jina_obdobi))

   print("Konec programu z důvodu zadání čísla 9")

teplota_pohoda()
