# Miten Playwright MCP -palvelimen käyttö sujui, ja löysikö agentti selaimella ongelmia?

Sain Playwright MCP -palvelimen toimimaan lisäämällä tiedostoon `opencode.json` seuraavan kohdan:

```json
"mcp": {
  "servers": {
    "playwright": {
      "type": "local",
      "command": ["npx", "-y", "@playwright/mcp@latest", "--browser", "chromium"],
      "enabled": true
    },
  },
},
```

Agentti ei löytänyt selaimella käyttöliittymästä ongelmia. Agentti kuitenkin
huomasi, että virheellinen siirto aiheuttaa virheen (HTTP 500) eikä sitä
käsitellä hallitusti.



# Ottiko agentti skillsin käyttöön ilman erillistä pyyntöä? Miten kuvauksen sanamuoto vaikutti siihen?

Agentti osasi ottaa skillsin käyttöön ilman erillistä pyyntöä. Kuvauksen
sanamuoto ohjeisti agenttia ottamaan skillsin käyttöön tarvittaessa.



# Milloin käyttäisit skillsiä, milloin prompt-tiedostoa ja milloin ohjetiedostoa?

Käyttäisin skillsiä, jos tarvitsen tarkan ohjeen jonkin satunnaisen operaation
tekemiseen agentin avulla. Tällöin agentti osaa ladata skillsin tarvittaessa ja
minun ei tarvitse erikseen ohjeistaa agenttia operaation tekemiseen.

Käyttäisin prompt-tiedostoa, jos haluan ekspliittisesti ohjeistaa agenttia
jonkin operaation tekemiseen. Voisin yhtä hyvin myös liittää ohjeen suoraan
chattiin.

Käyttäisin ohjetiedostoa, kun haluan antaa agentilla projektin keskeiset
tiedot, kuten ohjeet käynnistykseen ja testaukseen sekä yleiset
koodauskäytännöt. Kirjoittaisin ohjetiedostoon vain tärkeimmät asiat, joita
tarvitaan melkein aina.
