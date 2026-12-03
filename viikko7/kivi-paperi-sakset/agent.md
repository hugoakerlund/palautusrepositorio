# Päätyikö agentti toimivaan ratkaisuun, ja miten varmistuit siitä?

Agentin ratkaisu oli toimiva. Peliä pystyi pelaamaan käyttöliittymän kautta.
Varmistuin tästä lukemalla koodin ja sen testit huolellisesti läpi sekä
käyttämällä agentin luomaa käyttöliittymää.



# Kuinka paljon jouduit ohjaamaan agenttia matkan varrella?

Minun ei tarvinnut ohjata agenttia paljon. Kirjoitin ainoastaan kehotteet,
joissa kuvailin haluamani toiminnallisuuden muutamalla lauseella.



# Kuinka hyviä agentin tekemät testit olivat?

Agentin testit olivat selkeitä ja niissä oli hyödynnetty hyvin RobotFrameworkin
avainsanoja. Niissä testataan muun muassa, että jokainen pelimuoto on
pelattavissa, toinen pelaaja voittaa halutussa tilanteessa ja että pelin
nollaaminen toimii oikein. Testit kattoivat hyvin käyttöliittymän toiminnan.



# Onko agentin tekemä koodi ymmärrettävää, ja miten agentti muutti edellisessä tehtävässä tekemääsi koodia?

Agentin koodi oli enimmäkseen ymmärrettävää, mutta siinä oli hieman
toisteisuutta ja jotkin funktiot olivat melko pitkiä. Agentti muutti luokan
`KiviPaperiSakset` `pelaa` metodia lisäämällä siihen ehdon pelin
pysäyttämiseen. Muilta osin agentti ei koskenut edellisen tehtävän koodiin.



# Oliko itse tehtävän muutoksen tekeminen helppoa?

Itse tehtävän muutoksen tekeminen ei tuottanut vaikeuksia.



# Noudattiko agentti prompt-tiedoston ohjeita? Miten varmistit sen, ja pitikö prompt-tiedostoa muuttaa?

Agentti nuodatti prompt-tiedostossa olevia ohjeita. Agentti mainitsi kaikki
kohdat joihin käskin sen kiinnittää huomiota. Agentti listasi jokaisen
katselmoidun tiedoston eikä tehnyt muutoksia tiedostoihin katselmoinnin aikana.



# Mitä katselmointi löysi, ja olivatko löydökset aiheellisia?

Jotkin agentin mainitsemat asiat olivat aiheellisia. Esimerkiksi pelin
päättymisehto oli kirjattu kahdesti kahteen tiedostoon. Luokassa
`TekoalyParannettu` muistin kokoa ei oltu validoitu mitenkään ja siirron
valinta oli tehty virheellisesti. Lisäksi käyttöliittymän `/` -reitillä oli
monta vastuuta.



# Mitä uutta opit?

Prompt-tiedostot olivat minulle uutta ja en ollut ennen käyttänyt niitä.
Agentin tekemä tulostuksen uudelleen ohjaus `contextlib` -kirjastolla oli myös
uutta.
