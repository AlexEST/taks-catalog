# Taks — privaatsuspoliitika

In English: [privacy-policy.en.md](privacy-policy.en.md) · На русском: [privacy-policy.ru.md](privacy-policy.ru.md)

Kehtib alates: 25.12.2026

Arendaja: Alexander Chelpanov. Kontakt: alexander.chelpanov@proton.me.

Taks on Androidi rakendus, mis võrdleb elektripakette sinu enda tunnitarbimise põhjal.
Siin on kirjas, mida rakendus sinu andmetega teeb.

## Lühidalt

- Taksil ei ole kontot, oma serverit, analüütikat ega reklaami.
- Tarbimine, paketid, leping ja seaded on ainult sinu seadmes.
- Arendaja ei saa ühtegi sinu andmet.

## Mis on seadmes salvestatud

Rakendus hoiab seadmes ja mitte kusagil mujal:

- sinu tunnipõhist elektritarbimist — imporditud sinu valitud CSV-failist või laaditud
  Eleringi Estfeedi portaalist sinu enda API võtmega;
- sinu mõõtepunkti koodi (EIC);
- järgmise päeva börsihindu ja müüjate pakettide nimekirja;
- praegust lepingut: paketti, algus- ja lõppkuupäeva;
- rakenduse seadeid: keelt, teemat, hoiatuste lävesid;
- märget selle kohta, et Taks Pro on ostetud;
- sinu Estfeedi API võtit (client ID ja client secret), kui oled selle sisestanud. Võti on
  salvestatud krüpteeritult; krüpteerimisvõti on Android Keystore'is ega lahku seadmest.

Rakenduse andmed on Androidi pilvevarundusest ja seadmetevahelisest ülekandest välja
jäetud.

## Millal rakendus võrku kasutab

Rakendus pöördub nelja teenuse poole ja ainult nende poole:

1. **Eleringi hinnateenus** (`dashboard.elering.ee`) — avalike börsihindade laadimiseks.
   Päringus on kuupäevavahemik ja mitte midagi sinu kohta.
2. **Eleringi Estfeedi portaal** (`kc.elering.ee`, `estfeed.elering.ee`) — ainult siis, kui
   oled sisestanud oma API võtme. Rakendus saadab võtme sisselogimiseks Eleringile ja laadib
   sinu mõõtepunkti mõõteandmed seadmesse. Elering töötleb neid päringuid oma tingimuste
   alusel. Taksi arendaja ei saa ei sinu võtit ega mõõteandmeid.
3. **GitHub** (`raw.githubusercontent.com`) — müüjate pakettide avaliku nimekirja
   laadimiseks. Päringus pole midagi sinu kohta.
4. **Google Play** — kui ostad või taastad Taks Pro. Ostu teeb Google Play Google'i
   tingimuste alusel; arendaja makseandmeid ei saa. Rakendusse kuuluv Google Play Billingu
   teek võib saata Google'ile tehnilist teavet oma töö kohta.

Nagu iga internetiühenduse puhul, näeb iga neist teenustest IP-aadressi, millelt sinu
seade ühendub.

## Mida arendaja saab

Rakendusest — mitte midagi. Taksis ei ole analüütika, krahhiaruannete ega reklaami
komponente. Google Play võib näidata arendajale rakenduse koondstatistikat ja
krahhiaruandeid — olenevalt sinu seadme ja Google'i konto seadetest.

## Teavitused

Hoiatused ja lepingu meeldetuletused luuakse sinu seadmes seal salvestatud andmete põhjal.
Tõuketeavituste teenust ei kasutata.

## Andmete kustutamine

- **Seaded → Kustuta kõik andmed** eemaldab seadmest tarbimise, hinnad, praeguse lepingu
  ja API võtme.
- Rakenduse eemaldamine kustutab kõik, mida see on salvestanud.

Kuna arendajal sinu andmeid ei ole, pole arendaja poolel midagi kustutada.

## Lapsed

Rakendus ei ole mõeldud lastele ega kogu kellegi kohta andmeid.

## Poliitika muudatused

Kui rakenduse käitumine muutub, uuendatakse seda lehte ja koos sellega ülal olevat
kuupäeva.
