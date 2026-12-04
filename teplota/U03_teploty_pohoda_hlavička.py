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

Verze : 1.0 261204 = podle zadání
        2.0 261204 = testovat jen jednu hranici pásma
        3.0 261204 = hranice pásem v proměnných 
        4.0 = správná (hierarchická) konstrukce názvů
        5.0 = texty zpráv definovat na začátku v datech
        6.0 = definice hranic pásem a textů zpráv v jedné řádce, také printy v podmíněných příkazech v jedné řádce, grafické oddělení sekcí
        7.0 = nahrazení několika jednoduchých proměnných jednoho (sub)pásma jednou strukturaovanou proměnnou
        8.0 = místo indexů do seznamu použij pojmenovné konstanty
        9.0 = strukturované proměnné z V7 dát do slovníku a adresování dat pásem udělat přes klíče slovníku

Datum : 4.12.2026
'''
while True:
   teplota = int(input("Zadej venkovní teplotu: "))

   if teplota == 0:
      print("Nula stupňů \nPOZOR hrozí námraza")
   elif teplota > 0:
      print ("Teplé pásmo \nTeplota je kladná")
      if teplota < 18:
         print("Teplé pásmo, Je chladno, POZOR dobře se obleč")
      elif teplota < 25:
         print("Teplé pásmo, Je pohoda, žádné varování")
      elif teplota < 40:
         print("Je horko, POZOR nezapomeň na pití")
      elif teplota < 100:
         print("Pekelné vedro, POZOR vůbec nevycházej")
      else:
         print("Vaří se voda, POZOR vůbec nevycházej")
   else:
      print("Studené pásmo \nTeplota je záporná")   
      if teplota < -10:
         print("Studené pásmo, arktida, POZOR vůbec nevycházej")
      else:
         print("Studené pásmo, mrzne, POZOR nechoď bez čepice")