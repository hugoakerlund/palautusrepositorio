---
name: ui-testaus
description: 'Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymä.'
metadata:
    opencode/slash: 'true'
---
1. Käynnistä sovellus komennolla `uv run python src/web.py`. Sovellus toimii portissa 5000.
2. Avaa sovellus selaimessa ja käy läpi jokainen sivu. Testaus tehdään Playwright MCP:n avulla.
3. Kaikki kolme pelimoodia testataan: Kaksi pelaajaa, Tekoäly, Parannettu tekoäly.
4. Virheellinen syöte testataan.
5. Pelin päättyminen kahden pisteen johtoon, jos pisteitä on vähintään kolme.
6. Kirjaa testatut tilanteet ja niiden lopputulokset listana.
